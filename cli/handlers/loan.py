from repositories.loan_repository import LoanRepository
from services.loan_service import LoanService

def borrow(args):
    """Borrows a book copy using the LoanService."""
    loan = LoanService.borrow_book(args.member_id, args.copy_id)
    
    if not loan:
        print("Loan failed. Check member status or copy availability.")
        return
 
    print(f"Book copy {args.copy_id} loaned to member {args.member_id}.")
    print(f"   Due Date: {loan.due_date}")

def return_(args):
    """Returns a book copy using the LoanService."""
    success = LoanService.return_book(args.loan_id)
    
    if not success:
        print("Failed to return loan. Loan may not exist or is already returned/lost.")
        
    fine = LoanService.calculate_fine(args.loan_id)
    
    print(f"Loan {args.loan_id} marked as returned.")
    if fine > 0:
        print(f"   Fine calculated: ${fine:.2f}")
        
def list_(args):
    if args.overdue:
        loans = LoanRepository.list_overdue_loans()
    elif args.active:
        loans = LoanRepository.list_all("Active")
    elif args.member_id:
        loans = LoanRepository.list_active_loans_by_member(args.member_id)
    else:
        loans = LoanRepository.list_all()

    if not loans:
        print("No loans found")
        return

    for loan in loans:
        fine = LoanService.calculate_fine(loan.loan_id)

        print(
            f"[{loan.loan_id}] "
            f"Member {loan.member_id} | "
            f"Copy {loan.copy_id} | "
            f"Due {loan.due_date} | "
            f"Status {loan.status} | "
            f"Fine ${fine:.2f}"
        )

def show(args):
    loan = LoanRepository.get_by_id(args.loan_id)
    if not loan:
        print(f"Loan {args.loan_id} not found")
        return
        
    fine = LoanService.calculate_fine(loan.loan_id)
    print(f"""
    Loan ID     : {loan.loan_id}
    Member ID   : {loan.member_id}
    Copy ID     : {loan.copy_id}
    Loan date   : {loan.loan_date}
    Due date    : {loan.due_date}
    Return date : {loan.return_date or '-'}
    Status      : {loan.status}
    Fine        : ${fine:.2f}
    """)