from models.base import BaseModel


class Member(BaseModel):
    def __init__(
        self,
        first_name: str,
        last_name: str,
        email: str,
        phone: str = None,
        status: str = "Active",
        membership_date: str = None,
        member_id: int = None,
        created_at: str = None,
        updated_at: str = None
    ):
        self.member_id = member_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.phone = phone
        self.status = status
        self.membership_date = membership_date
        self.created_at = created_at
        self.updated_at = updated_at

    def pretty(self) -> str:
        return (
            f"Member ID : {self.member_id}\n"
            f"Name      : {self.first_name} {self.last_name}\n"
            f"Email     : {self.email}\n"
            f"Phone     : {self.phone}\n"
            f"Status    : {self.status}\n"
            f"Joined    : {self.membership_date}\n"
            f"{'-' * 30}"
    )
    
    @classmethod
    def from_row(cls, row):
        return cls(
            first_name=row["first_name"],
            last_name=row["last_name"],
            email=row["email"],
            phone=row["phone"],
            status=row["status"],
            membership_date=row["membership_date"],
            member_id=row["member_id"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )