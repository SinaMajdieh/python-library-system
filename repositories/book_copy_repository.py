from database.db import get_connection
from models.book_copy import BookCopy


class BookCopyRepository:

    @staticmethod
    def add(book_copy: BookCopy) -> BookCopy:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO book_copies (
                book_id,
                acquisition_date,
                location,
                status
            )
            VALUES (?, ?, ?, ?)
        """, (
            book_copy.book_id,
            book_copy.acquisition_date,
            book_copy.location,
            book_copy.status
        ))

        conn.commit()
        book_copy.copy_id = cursor.lastrowid
        conn.close()

        return book_copy

    @staticmethod
    def get_by_id(copy_id: int) -> BookCopy | None:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM book_copies
            WHERE copy_id = ?
        """, (copy_id,))

        row = cursor.fetchone()
        conn.close()

        if row is None:
            return None

        return BookCopy(
            copy_id=row["copy_id"],
            book_id=row["book_id"],
            acquisition_date=row["acquisition_date"],
            location=row["location"],
            status=row["status"],
            created_at=row["created_at"],
            updated_at=row["updated_at"]
        )

    @staticmethod
    def list_by_book(book_id: int) -> list[BookCopy]:
        """
        Return all copies of a specific book.
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM book_copies
            WHERE book_id = ?
            ORDER BY copy_id
        """, (book_id,))

        rows = cursor.fetchall()
        conn.close()

        return [
            BookCopy(
                copy_id=row["copy_id"],
                book_id=row["book_id"],
                acquisition_date=row["acquisition_date"],
                location=row["location"],
                status=row["status"],
                created_at=row["created_at"],
                updated_at=row["updated_at"]
            )
            for row in rows
        ]

    @staticmethod
    def update(book_copy: BookCopy) -> bool:
        """
        Update an existing book copy.
        """
        if book_copy.copy_id is None:
            raise ValueError("copy_id is required for update")

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE book_copies
            SET
                book_id = ?,
                acquisition_date = ?,
                location = ?,
                status = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE copy_id = ?
        """, (
            book_copy.book_id,
            book_copy.acquisition_date,
            book_copy.location,
            book_copy.status,
            book_copy.copy_id
        ))

        conn.commit()
        updated = cursor.rowcount > 0
        conn.close()

        return updated

    @staticmethod
    def delete(copy_id: int) -> bool:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM book_copies
            WHERE copy_id = ?
        """, (copy_id,))

        conn.commit()
        deleted = cursor.rowcount > 0
        conn.close()

        return deleted

    @staticmethod
    def list_available_by_book(book_id: int) -> list[BookCopy]:
        """
        Return only available copies of a book.
        (Very useful for loan logic)
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM book_copies
            WHERE book_id = ?
              AND status = 'Available'
            ORDER BY copy_id
        """, (book_id,))

        rows = cursor.fetchall()
        conn.close()

        return [
            BookCopy(
                copy_id=row["copy_id"],
                book_id=row["book_id"],
                acquisition_date=row["acquisition_date"],
                location=row["location"],
                status=row["status"],
                created_at=row["created_at"],
                updated_at=row["updated_at"]
            )
            for row in rows
        ]
