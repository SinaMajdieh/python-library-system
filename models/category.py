from models.base import BaseModel


class Category(BaseModel):
    def __init__(
        self,
        name: str,
        description: str = None,
        category_id: int = None,
        created_at: str = None,
        updated_at: str = None
    ):
        self.category_id = category_id
        self.name = name
        self.description = description
        self.created_at = created_at
        self.updated_at = created_at

    def pretty(self) -> str:
        return (
            f"Category ID : {self.category_id}\n"
            f"Name        : {self.name}\n"
            f"Description : {self.description}\n"
            f"Created At  : {self.created_at}\n"
            f"Updated At  : {self.updated_at}\n"
            f"{'-' * 30}"
        )

    @classmethod
    def from_row(cls, row):
        return cls(
            name=row["name"],
            description=row["description"],
            category_id=row["category_id"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )