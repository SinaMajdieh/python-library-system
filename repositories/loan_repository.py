from database.db import get_connection
from models.loan import Loan
from repositories.book_copy_repository import BookCopyRepository
from models.book_copy import BookCopy
import datetime


class LoanRepository:

    @staticmethod
    def add(loan: Loan) -> Loan | None:
        """
        Records a new loan.
        Updates the status of the corresponding BookCopy to 'Borrowed'.
        """
        conn = get_connection()
        cursor = conn.cursor()

        try:
            # 1. Check if the book copy is available
            book_copy = BookCopyRepository.get_by_id(loan.copy_id)
            if book_copy is None or book_copy.status != 'Available':
                print(f"Error: Book copy {loan.copy_id} is not available for loan.")
                return None

            # 2. Insert the new loan record
            cursor.execute("""
                INSERT INTO loans (
                    copy_id,
                    member_id,
                    loan_date,
                    due_date,
                    status
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                loan.copy_id,
                loan.member_id,
                loan.loan_date,
                loan.due_date,
                loan.status
            ))
            loan.loan_id = cursor.lastrowid

            conn.commit()
            
            # 3. Update the book copy status to 'Borrowed'
            book_copy.status = 'Borrowed'
            BookCopyRepository.update(book_copy) # This will commit its own transaction

            return loan

        except Exception as e:
            conn.rollback()
            print(f"Error adding loan: {e}")
            return None
        finally:
            conn.close()

    @staticmethod
    def get_by_id(loan_id: int) -> Loan | None:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM loans
            WHERE loan_id = ?
        """, (loan_id,))

        row = cursor.fetchone()
        conn.close()

        if row is None:
            return None

        return Loan(
            loan_id=row["loan_id"],
            copy_id=row["copy_id"],
            member_id=row["member_id"],
            loan_date=row["loan_date"],
            due_date=row["due_date"],
            return_date=row["return_date"],
            status=row["status"],
            created_at=row["created_at"],
            updated_at=row["updated_at"]
        )

    @staticmethod
    def list_all(status_filter: str | None = None) -> list[Loan]:
        conn = get_connection()
        cursor = conn.cursor()

        query = "SELECT * FROM loans"
        params = []

        if status_filter:
            query += " WHERE status = ?"
            params.append(status_filter)
        
        query += " ORDER BY loan_date DESC"

        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()

        return [
            Loan(
                loan_id=row["loan_id"],
                copy_id=row["copy_id"],
                member_id=row["member_id"],
                loan_date=row["loan_date"],
                due_date=row["due_date"],
                return_date=row["return_date"],
                status=row["status"],
                created_at=row["created_at"],
                updated_at=row["updated_at"]
            )
            for row in rows
        ]

    @staticmethod
    def list_active_loans_by_member(member_id: int) -> list[Loan]:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM loans
            WHERE member_id = ? AND status = 'Active'
            ORDER BY due_date ASC
        """, (member_id,))

        rows = cursor.fetchall()
        conn.close()

        return [
            Loan(
                loan_id=row["loan_id"],
                copy_id=row["copy_id"],
                member_id=row["member_id"],
                loan_date=row["loan_date"],
                due_date=row["due_date"],
                return_date=row["return_date"],
                status=row["status"],
                created_at=row["created_at"],
                updated_at=row["updated_at"]
            )
            for row in rows
        ]

    @staticmethod
    def list_overdue_loans() -> list[Loan]:
        conn = get_connection()
        cursor = conn.cursor()

        # Find loans that are 'Active' and whose due_date has passed
        cursor.execute("""
            SELECT * FROM loans
            WHERE status = 'Active' AND due_date < CURRENT_DATE
            ORDER BY due_date ASC
        """)

        rows = cursor.fetchall()
        conn.close()

        return [
            Loan(
                loan_id=row["loan_id"],
                copy_id=row["copy_id"],
                member_id=row["member_id"],
                loan_date=row["loan_date"],
                due_date=row["due_date"],
                return_date=row["return_date"],
                status=row["status"],
                created_at=row["created_at"],
                updated_at=row["updated_at"]
            )
            for row in rows
        ]

    @staticmethod
    def update(loan: Loan) -> bool:
        """
        Updates an existing loan.
        Handles status changes for the corresponding BookCopy (e.g., on return or lost).
        """
        if loan.loan_id is None:
            raise ValueError("loan_id is required for update")

        conn = get_connection()
        cursor = conn.cursor()
        
        try:
            old_loan = LoanRepository.get_by_id(loan.loan_id)
            if old_loan is None:
                raise ValueError(f"Loan with ID {loan.loan_id} not found.")

            # Update the loan record
            cursor.execute("""
                UPDATE loans
                SET
                    copy_id = ?,
                    member_id = ?,
                    loan_date = ?,
                    due_date = ?,
                    return_date = ?,
                    status = ?,
                    updated_at = CURRENT_TIMESTAMP
                WHERE loan_id = ?
            """, (
                loan.copy_id,
                loan.member_id,
                loan.loan_date,
                loan.due_date,
                loan.return_date,
                loan.status,
                loan.loan_id
            ))
            
            conn.commit()
            updated = cursor.rowcount > 0

            # Handle BookCopy status update based on loan status change
            if updated and old_loan.status != loan.status:
                book_copy = BookCopyRepository.get_by_id(loan.copy_id)
                if book_copy:
                    if loan.status == 'Returned' and book_copy.status == 'Borrowed':
                        book_copy.status = 'Available'
                        BookCopyRepository.update(book_copy)
                    elif loan.status == 'Lost' and book_copy.status == 'Borrowed':
                        book_copy.status = 'Lost'
                        BookCopyRepository.update(book_copy)
                    elif loan.status == 'Active' and book_copy.status == 'Available': # e.g. if a loan was accidentally marked returned and set back to active
                        book_copy.status = 'Borrowed'
                        BookCopyRepository.update(book_copy)

            return updated
        except Exception as e:
            conn.rollback()
            print(f"Error updating loan: {e}")
            return False
        finally:
            conn.close()


    @staticmethod
    def delete(loan_id: int) -> bool:
        """
        Physically deletes a loan record.
        This does NOT automatically change BookCopy status.
        Care should be taken when using this, as typically a 'Returned' or 'Lost' status is preferred.
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM loans
            WHERE loan_id = ?
        """, (loan_id,))

        conn.commit()
        deleted = cursor.rowcount > 0
        conn.close()

        return deleted

    @staticmethod
    def mark_as_returned(loan_id: int) -> bool:
        """
        Sets loan status to 'Returned' and updates BookCopy status to 'Available'.
        """
        loan = LoanRepository.get_by_id(loan_id)
        if loan is None:
            return False

        if loan.status == 'Returned': # Already returned
            return True

        loan.status = 'Returned'
        loan.return_date = datetime.date.today().isoformat()
        return LoanRepository.update(loan)

    @staticmethod
    def mark_as_lost(loan_id: int) -> bool:
        """
        Sets loan status to 'Lost' and updates BookCopy status to 'Lost'.
        """
        loan = LoanRepository.get_by_id(loan_id)
        if loan is None:
            return False
        
        if loan.status == 'Lost': # Already lost
            return True

        loan.status = 'Lost'
        # return_date might not be applicable for a lost book,
        # but for consistency, we could set it to the date it was marked lost.
        loan.return_date = datetime.date.today().isoformat() 
        return LoanRepository.update(loan)
