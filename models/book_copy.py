from models.base import BaseModel


class BookCopy(BaseModel):
    def __init__(
        self,
        book_id: int,
        acquisition_date: str = None,
        location: str = None,
        status: str = "Available",
        copy_id: int = None,
        created_at: str = None,
        updated_at: str = None
    ):
        self.copy_id = copy_id
        self.book_id = book_id
        self.acquisition_date = acquisition_date
        self.location = location
        self.status = status
        self.created_at = created_at
        self.updated_at = updated_at

    def pretty(self) -> str:
        return (
            f"Copy ID       : {self.copy_id}\n"
            f"Book ID      : {self.book_id}\n"
            f"Acquisition Date: {self.acquisition_date}\n"
            f"Location     : {self.location}\n"
            f"Status       : {self.status}\n"
            f"Created At   : {self.created_at}\n"
            f"Updated At   : {self.updated_at}\n"
            f"{'-' * 30}"
        )

    @classmethod
    def from_row(cls, row):
        return cls(
            book_id=row["book_id"],
            acquisition_date=row["acquisition_date"],
            location=row["location"],
            status=row["status"],
            copy_id=row["copy_id"],
            author_id=row["author_id"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],

        )
