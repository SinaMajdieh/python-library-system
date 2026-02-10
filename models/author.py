from models.base import BaseModel


class Author(BaseModel):
    def __init__(
        self,
        first_name: str,
        last_name: str,
        biography: str = None,
        birth_date: str = None,
        nationality: str = None,
        author_id: int = None,
        created_at: str = None,
        updated_at: str = None
    ):
        self.author_id = author_id
        self.first_name = first_name
        self.last_name = last_name
        self.biography = biography
        self.birth_date = birth_date
        self.nationality = nationality
        self.created_at = created_at
        self.updated_at = updated_at

    def pretty(self):
        return (
            f"Author ID   : {self.author_id}\n"
            f"First Name  : {self.first_name}\n"
            f"Last Name   : {self.last_name}\n"
            f"Biography   : {self.biography}\n"
            f"Birth Date  : {self.birth_date}\n"
            f"Nationality : {self.nationality}\n"
            f"Created At  : {self.created_at}\n"
            f"Updated At  : {self.updated_at}\n"
            f"{'-' * 30}"
        )

    @classmethod
    def from_row(cls, row):
        return cls(
            first_name=row["first_name"],
            last_name=row["last_name"],
            biography=row["biography"],
            birth_date=row["birth_date"],
            nationality=row["nationality"],
            author_id=row["author_id"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],

        )
