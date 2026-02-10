from database.db import get_connection
from models.category import Category


class CategoryRepository:

    @staticmethod
    def add(category: Category) -> Category:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO categories (name, description)
            VALUES (?, ?)
        """, (
            category.name,
            category.description
        ))

        conn.commit()
        category.category_id = cursor.lastrowid
        conn.close()

        return category

    @staticmethod
    def get_by_id(category_id: int) -> Category | None:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM categories
            WHERE category_id = ?
        """, (category_id,))

        row = cursor.fetchone()
        conn.close()

        if row is None:
            return None

        return Category(
            category_id=row["category_id"],
            name=row["name"],
            description=row["description"],
            created_at=row["created_at"],
            updated_at=row["updated_at"]
        )

    @staticmethod
    def list_all() -> list[Category]:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM categories
            ORDER BY name
        """)

        rows = cursor.fetchall()
        conn.close()

        return [
            Category(
                category_id=row["category_id"],
                name=row["name"],
                description=row["description"],
                created_at=row["created_at"],
                updated_at=row["updated_at"]
            )
            for row in rows
        ]

    @staticmethod
    def update(category: Category) -> bool:
        """
        Update an existing category.
        """
        if category.category_id is None:
            raise ValueError("category_id is required for update")

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE categories
            SET
                name = ?,
                description = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE category_id = ?
        """, (
            category.name,
            category.description,
            category.category_id
        ))

        conn.commit()
        updated = cursor.rowcount > 0
        conn.close()

        return updated

    @staticmethod
    def delete(category_id: int) -> bool:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM categories
            WHERE category_id = ?
        """, (category_id,))

        conn.commit()
        deleted = cursor.rowcount > 0
        conn.close()

        return deleted
