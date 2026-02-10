from repositories.loan_repository import LoanRepository
from repositories.book_copy_repository import BookCopyRepository
from repositories.member_repository import MemberRepository
from models.loan import Loan
from models.book_copy import BookCopy
from models.member import Member
import datetime

# Business Rule: Default loan duration is 14 days
DEFAULT_LOAN_DAYS = 14

class LoanService:
    """
    Manages the business logic related to borrowing, returning, and renewing loans.
    """

    # --- Core Loan Operations ---

    @staticmethod
    def borrow_book(member_id: int, book_copy_id: int) -> Loan | None:
        """
        Handles the entire borrowing process, including checks.
        """
        # 1. Check Member Status
        member = MemberRepository.get_by_id(member_id)
        if member is None or member.status != 'Active':
            print("Error: Member is inactive or not found.")
            return None

        # 2. Check Book Copy Status
        book_copy = BookCopyRepository.get_by_id(book_copy_id)
        if book_copy is None or book_copy.status != 'Available':
            print(f"Error: Book copy {book_copy_id} is not available for loan.")
            return None
        

        # 3. Calculate Due Date (Business Logic)
        loan_date = datetime.date.today()
        due_date = loan_date + datetime.timedelta(days=DEFAULT_LOAN_DAYS)

        # 4. Create Loan Object
        new_loan = Loan(
            copy_id=book_copy_id,
            member_id=member_id,
            loan_date=loan_date.isoformat(),
            due_date=due_date.isoformat(),
            status="Active"
        )

        # 5. Add loan and update copy status (handled internally by LoanRepository.add)
        return LoanRepository.add(new_loan)

    @staticmethod
    def return_book(loan_id: int) -> bool:
        """
        Marks a loan as returned.
        The BookCopy status update is handled inside the LoanRepository.
        """
        return LoanRepository.mark_as_returned(loan_id)

    @staticmethod
    def renew_loan(loan_id: int) -> bool:
        """
        Handles the complex logic for renewing a loan.
        Business Rules: 
        1. Loan must be 'Active'.
        2. Loan cannot be overdue.
        """
        loan = LoanRepository.get_by_id(loan_id)

        if loan is None:
            print(f"Error: Loan {loan_id} not found.")
            return False

        if loan.status != 'Active':
            print(f"Error: Loan {loan_id} is not Active (Current status: {loan.status}).")
            return False

        # Check if overdue
        today = datetime.date.today()
        due_date_obj = datetime.date.fromisoformat(loan.due_date)
        
        if today > due_date_obj:
            print("Error: Cannot renew an overdue loan.")
            return False
            
        # Business Logic: Calculate new due date
        new_due_date = due_date_obj + datetime.timedelta(days=DEFAULT_LOAN_DAYS)
        
        # Update Loan Model
        loan.due_date = new_due_date.isoformat()
        
        # Update the database
        return LoanRepository.update(loan)


    # --- Reporting and Check Operations ---
    
    @staticmethod
    def get_member_overdue_status(member_id: int) -> bool:
        """
        Checks if a member has any overdue active loans.
        """
        active_loans = LoanRepository.list_active_loans_by_member(member_id)
        today = datetime.date.today()
        
        for loan in active_loans:
            due_date_obj = datetime.date.fromisoformat(loan.due_date)
            if due_date_obj < today:
                # We should update its status to 'Overdue' in the DB here
                # For now, just report the status
                return True
        return False
    
    @staticmethod
    def calculate_fine(loan_id: int) -> float:
        """
        Calculates the fine (jareeme) for a given loan.
        Business Rule: Fine is $0.50 per day overdue.
        """
        loan = LoanRepository.get_by_id(loan_id)
        if loan is None or loan.status == 'Active':
            return 0.0

        # Determine the final return date (or today if status is 'Overdue')
        if loan.status == 'Returned' or loan.status == 'Lost':
            end_date = datetime.date.fromisoformat(loan.return_date)
        elif loan.status == 'Overdue':
            end_date = datetime.date.today()
        else: # Active loan or other status
            return 0.0

        due_date_obj = datetime.date.fromisoformat(loan.due_date)
        
        if end_date <= due_date_obj:
            return 0.0 # Not overdue
        
        overdue_days = (end_date - due_date_obj).days
        FINE_PER_DAY = 0.50 # Change this based on your library rules

        return overdue_days * FINE_PER_DAY
