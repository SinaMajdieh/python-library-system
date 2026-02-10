from database.db import get_connection
from models.author import Author

class AuthorRepository:

    @staticmethod
    def add(author: Author) -> Author:
        """
        Insert a new author into the database.
        Returns the Author with author_id set.
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO authors (
                first_name,
                last_name,
                biography,
                birth_date,
                nationality
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            author.first_name,
            author.last_name,
            author.biography,
            author.birth_date,
            author.nationality
        ))

        conn.commit()
        author.author_id = cursor.lastrowid

        conn.close()
        return author

    @staticmethod
    def update(author: Author) -> bool:
        """
        Update an existing author.
        Returns True if updated, False if author_id not found.
        """
        if author.author_id is None:
            raise ValueError("author_id is required for update")

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE authors
            SET
                first_name = ?,
                last_name = ?,
                biography = ?,
                birth_date = ?,
                nationality = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE author_id = ?
        """, (
            author.first_name,
            author.last_name,
            author.biography,
            author.birth_date,
            author.nationality,
            author.author_id
        ))

        conn.commit()
        updated = cursor.rowcount > 0
        conn.close()

        return updated

    @staticmethod
    def get_by_id(author_id: int) -> Author | None:
        """
        Get a single author by ID.
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM authors
            WHERE author_id = ?
        """, (author_id,))

        row = cursor.fetchone()
        conn.close()

        if row is None:
            return None

        return Author(
            author_id=row["author_id"],
            first_name=row["first_name"],
            last_name=row["last_name"],
            biography=row["biography"],
            birth_date=row["birth_date"],
            nationality=row["nationality"],
            created_at=row["created_at"],
            updated_at=row["updated_at"]
        )

    @staticmethod
    def list_all() -> list[Author]:
        """
        Return all authors.
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM authors
            ORDER BY last_name, first_name
        """)

        rows = cursor.fetchall()
        conn.close()

        authors = []
        for row in rows:
            authors.append(
                Author(
                    author_id=row["author_id"],
                    first_name=row["first_name"],
                    last_name=row["last_name"],
                    biography=row["biography"],
                    birth_date=row["birth_date"],
                    nationality=row["nationality"],
                    created_at=row["created_at"],
                    updated_at=row["updated_at"]
                )
            )

        return authors

    @staticmethod
    def delete(author_id: int) -> bool:
        """
        Delete an author by ID.
        Returns True if deleted, False otherwise.
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM authors
            WHERE author_id = ?
        """, (author_id,))

        conn.commit()
        deleted = cursor.rowcount > 0
        conn.close()

        return deleted
