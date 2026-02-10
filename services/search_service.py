from database.db import get_connection, table_exists, column_exists
from models.registry import MODEL_REGISTRY

class SearchService:

    @staticmethod
    def search(table, field, value, mode="equal"):
        if not table_exists(table):
            raise ValueError(f"Table '{table}' does not exist")

        if not column_exists(table, field):
            raise ValueError(f"Field '{field}' does not exist in '{table}'")

        if table not in MODEL_REGISTRY:
            raise ValueError(f"Table '{table}' is not registered")

        mode_cls = MODEL_REGISTRY[table]

        if mode == "contains":
            sql = f"SELECT * FROM {table} WHERE {field} LIKE ?"
            params = (f"%{value}%",)
        else:
            sql = f"SELECT * FROM {table} WHERE {field} = ?"
            params = (value,)

        with get_connection() as conn:
            rows = conn.execute(sql, params).fetchall()

        return [mode_cls.from_row(row) for row in rows]