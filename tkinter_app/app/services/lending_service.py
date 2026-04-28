from app.utils.db import get_db_connection, dict_fetchone, dict_fetchall
from datetime import date, timedelta

class LendingService:
    @staticmethod
    def lend_book(book_id, member_id, days=14):
        conn = get_db_connection()
        if not conn: return False, "Database connection failed"
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT available_quantity FROM books WHERE id = ?", (book_id,))
            book = dict_fetchone(cursor)
            if not book or book['available_quantity'] <= 0:
                return False, "Book not available"
                
            lend_date = date.today()
            due_date = lend_date + timedelta(days=days)
            
            cursor.execute(
                "INSERT INTO lending (book_id, member_id, lend_date, due_date) VALUES (?, ?, ?, ?)",
                (book_id, member_id, lend_date, due_date)
            )
            
            cursor.execute(
                "UPDATE books SET available_quantity = available_quantity - 1 WHERE id = ?",
                (book_id,)
            )
            
            conn.commit()
            return True, "Book lent successfully"
        except Exception as e:
            conn.rollback()
            return False, str(e)
        finally:
            if conn:
                cursor.close()
                conn.close()

    @staticmethod
    def return_book(lending_id):
        conn = get_db_connection()
        if not conn: return False, "Database connection failed"
        try:
            cursor = conn.cursor()
            
            cursor.execute("SELECT book_id, due_date, return_date FROM lending WHERE id = ?", (lending_id,))
            lending = dict_fetchone(cursor)
            
            if not lending or lending['return_date'] is not None:
                return False, "Invalid lending record or already returned"
                
            return_date = date.today()
            
            cursor.execute("UPDATE lending SET return_date = ? WHERE id = ?", (return_date, lending_id))
            
            cursor.execute("UPDATE books SET available_quantity = available_quantity + 1 WHERE id = ?", (lending['book_id'],))
            
            fine_amount = 0
            if return_date > lending['due_date']:
                days_overdue = (return_date - lending['due_date']).days
                fine_amount = days_overdue * 1.0
                cursor.execute(
                    "INSERT INTO fines (lending_id, amount, paid) VALUES (?, ?, 0)",
                    (lending_id, fine_amount)
                )
            
            conn.commit()
            msg = "Book returned successfully." + (f" Fine incurred: ${fine_amount}" if fine_amount > 0 else "")
            return True, msg
        except Exception as e:
            conn.rollback()
            return False, str(e)
        finally:
            if conn:
                cursor.close()
                conn.close()

    @staticmethod
    def get_active_lendings():
        conn = get_db_connection()
        if not conn: return []
        try:
            cursor = conn.cursor()
            query = """
                SELECT l.id, b.title, m.first_name, m.last_name, l.lend_date, l.due_date
                FROM lending l
                JOIN books b ON l.book_id = b.id
                JOIN members m ON l.member_id = m.id
                WHERE l.return_date IS NULL
            """
            cursor.execute(query)
            return dict_fetchall(cursor)
        finally:
            if conn:
                cursor.close()
                conn.close()
                
    @staticmethod
    def get_unpaid_fines():
        conn = get_db_connection()
        if not conn: return []
        try:
            cursor = conn.cursor()
            query = """
                SELECT f.id as fine_id, f.amount, m.first_name, m.last_name, b.title, l.return_date
                FROM fines f
                JOIN lending l ON f.lending_id = l.id
                JOIN members m ON l.member_id = m.id
                JOIN books b ON l.book_id = b.id
                WHERE f.paid = 0
            """
            cursor.execute(query)
            return dict_fetchall(cursor)
        finally:
            if conn:
                cursor.close()
                conn.close()
                
    @staticmethod
    def pay_fine(fine_id):
        conn = get_db_connection()
        if not conn: return False, "Database connection failed"
        try:
            cursor = conn.cursor()
            cursor.execute("UPDATE fines SET paid = 1 WHERE id = ?", (fine_id,))
            conn.commit()
            return True, "Fine paid successfully"
        except Exception as e:
            return False, str(e)
        finally:
            if conn:
                cursor.close()
                conn.close()
