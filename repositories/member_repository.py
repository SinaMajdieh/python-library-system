from database.db import get_connection
from models.member import Member


class MemberRepository:

    @staticmethod
    def add(member: Member) -> Member:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO members (
                first_name,
                last_name,
                email,
                phone,
                membership_date,
                status
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            member.first_name,
            member.last_name,
            member.email,
            member.phone,
            member.membership_date,
            member.status
        ))

        conn.commit()
        member.member_id = cursor.lastrowid
        conn.close()

        return member

    @staticmethod
    def get_by_id(member_id: int) -> Member | None:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM members
            WHERE member_id = ?
        """, (member_id,))

        row = cursor.fetchone()
        conn.close()

        if row is None:
            return None

        return Member(
            member_id=row["member_id"],
            first_name=row["first_name"],
            last_name=row["last_name"],
            email=row["email"],
            phone=row["phone"],
            membership_date=row["membership_date"],
            status=row["status"],
            created_at=row["created_at"],
            updated_at=row["updated_at"]
        )

    @staticmethod
    def get_by_email(email: str) -> Member | None:
        """
        Useful for login / uniqueness checks.
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM members
            WHERE email = ?
        """, (email,))

        row = cursor.fetchone()
        conn.close()

        if row is None:
            return None

        return Member(
            member_id=row["member_id"],
            first_name=row["first_name"],
            last_name=row["last_name"],
            email=row["email"],
            phone=row["phone"],
            membership_date=row["membership_date"],
            status=row["status"],
            created_at=row["created_at"],
            updated_at=row["updated_at"]
        )

    @staticmethod
    def list_all(active_only: bool = False) -> list[Member]:
        conn = get_connection()
        cursor = conn.cursor()

        if active_only:
            cursor.execute("""
                SELECT * FROM members
                WHERE status = 'Active'
                ORDER BY last_name, first_name
            """)
        else:
            cursor.execute("""
                SELECT * FROM members
                ORDER BY last_name, first_name
            """)

        rows = cursor.fetchall()
        conn.close()

        return [
            Member(
                member_id=row["member_id"],
                first_name=row["first_name"],
                last_name=row["last_name"],
                email=row["email"],
                phone=row["phone"],
                membership_date=row["membership_date"],
                status=row["status"],
                created_at=row["created_at"],
                updated_at=row["updated_at"]
            )
            for row in rows
        ]

    @staticmethod
    def update(member: Member) -> bool:
        if member.member_id is None:
            raise ValueError("member_id is required for update")

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE members
            SET
                first_name = ?,
                last_name = ?,
                email = ?,
                phone = ?,
                membership_date = ?,
                status = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE member_id = ?
        """, (
            member.first_name,
            member.last_name,
            member.email,
            member.phone,
            member.membership_date,
            member.status,
            member.member_id
        ))

        conn.commit()
        updated = cursor.rowcount > 0
        conn.close()

        return updated

    @staticmethod
    def delete(member_id: int) -> bool:
        """
        Physical delete.
        (In real systems, often better to set status = 'Inactive')
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM members
            WHERE member_id = ?
        """, (member_id,))

        conn.commit()
        deleted = cursor.rowcount > 0
        conn.close()

        return deleted

    @staticmethod
    def deactivate(member_id: int) -> bool:
        """
        Soft delete / deactivate member.
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE members
            SET status = 'Inactive',
                updated_at = CURRENT_TIMESTAMP
            WHERE member_id = ?
        """, (member_id,))

        conn.commit()
        updated = cursor.rowcount > 0
        conn.close()

        return updated
    @staticmethod
    def activate(member_id: int) -> bool:
        """
        Soft delete / deactivate member.
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE members
            SET status = 'Active',
                updated_at = CURRENT_TIMESTAMP
            WHERE member_id = ?
        """, (member_id,))

        conn.commit()
        updated = cursor.rowcount > 0
        conn.close()

        return updated
