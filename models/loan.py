from models.base import BaseModel


class Loan(BaseModel):
    def __init__(
        self,
        copy_id: int,
        member_id: int,
        due_date: str,
        loan_date: str = None,
        return_date: str = None,
        status: str = "Active",
        loan_id: int = None,
        created_at: str = None,
        updated_at: str = None
    ):
        self.loan_id = loan_id
        self.copy_id = copy_id
        self.member_id = member_id
        self.loan_date = loan_date
        self.due_date = due_date
        self.return_date = return_date
        self.status = status
        self.created_at = created_at
        self.updated_at = updated_at

    def pretty(self) -> str:
        return (
            f"Loan ID   : {self.loan_id}\n"
            f"Copy ID   : {self.copy_id}\n"
            f"Member ID : {self.member_id}\n"
            f"Loan Date : {self.loan_date}\n"
            f"Due Date  : {self.due_date}\n"
            f"Return Date: {self.return_date}\n"
            f"Status    : {self.status}\n"
            f"{'-' * 30}"
        )

    @classmethod
    def from_row(cls, row):
        return cls(
            copy_id=row["copy_id"],
            member_id=row["member_id"],
            loan_date=row["loan_date"],
            due_date=row["due_date"],
            return_date=row["return_date"],
            status=row["status"],
            loan_id=row["loan_id"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )