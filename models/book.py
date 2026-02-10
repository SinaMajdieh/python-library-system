from models.base import BaseModel


class Book(BaseModel):
    def __init__(
        self,
        title: str,
        publication_year: int = None,
        pages: int = None,
        description: str = None,
        category_id: int = None,
        book_id: int = None,
        created_at: str = None,
        updated_at: str = None
    ):
        self.book_id = book_id
        self.title = title
        self.publication_year = publication_year
        self.pages = pages
        self.description = description
        self.category_id = category_id
        self.created_at = created_at
        self.updated_at = updated_at

    def pretty(self) -> str:
        return (
            f"Book ID       : {self.book_id}\n"
            f"Title         : {self.title}\n"
            f"Publication Year: {self.publication_year}\n"
            f"Pages        : {self.pages}\n"
            f"Description  : {self.description}\n"
            f"Category ID  : {self.category_id}\n"
            f"Created At   : {self.created_at}\n"
            f"Updated At   : {self.updated_at}\n"
            f"{'-' * 30}"
        )

    @classmethod
    def from_row(cls, row):
        return cls(
            title=row["title"],
            publication_year=row["publication_year"],
            pages=row["pages"],
            description=row["description"],
            book_id=row["book_id"],
            category_id=row["category_id"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )
