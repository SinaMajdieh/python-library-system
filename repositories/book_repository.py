from database.db import get_connection
from models.book import Book


class BookRepository:

    @staticmethod
    def add(book: Book) -> Book:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO books (
                title,
                publication_year,
                pages,
                description,
                category_id
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            book.title,
            book.publication_year,
            book.pages,
            book.description,
            book.category_id
        ))

        conn.commit()
        book.book_id = cursor.lastrowid
        conn.close()

        return book

    @staticmethod
    def get_by_id(book_id: int) -> Book | None:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM books
            WHERE book_id = ?
        """, (book_id,))

        row = cursor.fetchone()
        conn.close()

        if row is None:
            return None

        return Book(
            book_id=row["book_id"],
            title=row["title"],
            publication_year=row["publication_year"],
            pages=row["pages"],
            description=row["description"],
            category_id=row["category_id"],
            created_at=row["created_at"],
            updated_at=row["updated_at"]
        )

    @staticmethod
    def list_all() -> list[Book]:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM books
            ORDER BY title
        """)

        rows = cursor.fetchall()
        conn.close()

        return [
            Book(
                book_id=row["book_id"],
                title=row["title"],
                publication_year=row["publication_year"],
                pages=row["pages"],
                description=row["description"],
                category_id=row["category_id"],
                created_at=row["created_at"],
                updated_at=row["updated_at"]
            )
            for row in rows
        ]

    @staticmethod
    def update(book: Book) -> bool:
        """
        Update an existing book.
        """
        if book.book_id is None:
            raise ValueError("book_id is required for update")

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE books
            SET
                title = ?,
                publication_year = ?,
                pages = ?,
                description = ?,
                category_id = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE book_id = ?
        """, (
            book.title,
            book.publication_year,
            book.pages,
            book.description,
            book.category_id,
            book.book_id
        ))

        conn.commit()
        updated = cursor.rowcount > 0
        conn.close()

        return updated

    @staticmethod
    def delete(book_id: int) -> bool:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM books
            WHERE book_id = ?
        """, (book_id,))

        conn.commit()
        deleted = cursor.rowcount > 0
        conn.close()

        return deleted
