from app.utils.db import get_db_connection, dict_fetchall
from app.models.member import Member
from datetime import date

class MemberService:
    @staticmethod
    def get_all_members():
        conn = get_db_connection()
        if not conn: return []
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM members")
            rows = dict_fetchall(cursor)
            return [Member(**row) for row in rows]
        finally:
            if conn:
                cursor.close()
                conn.close()

    @staticmethod
    def add_member(first_name, last_name, email, phone):
        conn = get_db_connection()
        if not conn: return False, "Database connection failed"
        try:
            cursor = conn.cursor()
            reg_date = date.today()
            query = "INSERT INTO members (first_name, last_name, email, phone, registration_date) VALUES (?, ?, ?, ?, ?)"
            cursor.execute(query, (first_name, last_name, email, phone, reg_date))
            conn.commit()
            return True, "Member registered successfully"
        except Exception as e:
            return False, str(e)
        finally:
            if conn:
                cursor.close()
                conn.close()

    @staticmethod
    def update_member(member_id, first_name, last_name, email, phone):
        conn = get_db_connection()
        if not conn: return False, "Database error"
        try:
            cursor = conn.cursor()
            query = "UPDATE members SET first_name=?, last_name=?, email=?, phone=? WHERE id=?"
            cursor.execute(query, (first_name, last_name, email, phone, member_id))
            conn.commit()
            return True, "Member updated"
        except Exception as e:
            return False, str(e)
        finally:
            if conn:
                cursor.close()
                conn.close()

    @staticmethod
    def delete_member(member_id):
        conn = get_db_connection()
        if not conn: return False, "Database error"
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM members WHERE id=?", (member_id,))
            conn.commit()
            return True, "Member deleted"
        except Exception as e:
            return False, str(e)
        finally:
            if conn:
                cursor.close()
                conn.close()
