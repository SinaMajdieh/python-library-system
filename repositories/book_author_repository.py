from database.db import get_connection


class BookAuthorRepository:

    @staticmethod
    def add(book_id: int, author_id: int) -> None:
        """
        Link a book to an author.
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO book_authors (book_id, author_id)
            VALUES (?, ?)
        """, (book_id, author_id))

        conn.commit()
        conn.close()

    @staticmethod
    def delete(book_id: int, author_id: int) -> bool:
        """
        Remove link between a book and an author.
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM book_authors
            WHERE book_id = ? AND author_id = ?
        """, (book_id, author_id))

        conn.commit()
        deleted = cursor.rowcount > 0
        conn.close()

        return deleted

    @staticmethod
    def get_authors_by_book(book_id: int) -> list[int]:
        """
        Return list of author_ids for a given book.
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT author_id
            FROM book_authors
            WHERE book_id = ?
        """, (book_id,))

        rows = cursor.fetchall()
        conn.close()

        return [row["author_id"] for row in rows]

    @staticmethod
    def get_books_by_author(author_id: int) -> list[int]:
        """
        Return list of book_ids for a given author.
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT book_id
            FROM book_authors
            WHERE author_id = ?
        """, (author_id,))

        rows = cursor.fetchall()
        conn.close()

        return [row["book_id"] for row in rows]

    @staticmethod
    def replace_authors_for_book(book_id: int, author_ids: list[int]) -> None:
        """
        Replace all authors of a book (useful for update operations).
        """
        conn = get_connection()
        cursor = conn.cursor()

        # Remove old relations
        cursor.execute("""
            DELETE FROM book_authors
            WHERE book_id = ?
        """, (book_id,))

        # Insert new relations
        cursor.executemany("""
            INSERT INTO book_authors (book_id, author_id)
            VALUES (?, ?)
        """, [
            (book_id, author_id)
            for author_id in author_ids
        ])

        conn.commit()
        conn.close()
