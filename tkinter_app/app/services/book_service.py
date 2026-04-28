from app.utils.db import get_db_connection, dict_fetchall
from app.models.book import Book

class BookService:
    @staticmethod
    def get_all_books():
        conn = get_db_connection()
        if not conn:
            return []
        
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM books")
            rows = dict_fetchall(cursor)
            return [Book(**row) for row in rows]
        finally:
            if conn:
                cursor.close()
                conn.close()

    @staticmethod
    def add_book(title, author, isbn, quantity):
        conn = get_db_connection()
        if not conn:
            return False, "Database connection failed"
        
        try:
            cursor = conn.cursor()
            query = """INSERT INTO books (title, author, isbn, quantity, available_quantity) 
                       VALUES (?, ?, ?, ?, ?)"""
            cursor.execute(query, (title, author, isbn, quantity, quantity))
            conn.commit()
            return True, "Book added successfully"
        except Exception as e:
            return False, str(e)
        finally:
            if conn:
                cursor.close()
                conn.close()

    @staticmethod
    def delete_book(book_id):
        conn = get_db_connection()
        if not conn:
            return False, "Database connection failed"
        
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT quantity, available_quantity FROM books WHERE id = ?", (book_id,))
            book = cursor.fetchone()
            if book and book[0] != book[1]:
                return False, "Cannot delete book: Copies are currently lent out."
            
            cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
            conn.commit()
            return True, "Book deleted successfully"
        except Exception as e:
            return False, str(e)
        finally:
            if conn:
                cursor.close()
                conn.close()
                
    @staticmethod
    def update_book(book_id, title, author, isbn, quantity, available_quantity):
        conn = get_db_connection()
        if not conn:
            return False, "Database connection failed"
        try:
            cursor = conn.cursor()
            query = """UPDATE books SET title=?, author=?, isbn=?, quantity=?, available_quantity=? 
                       WHERE id=?"""
            cursor.execute(query, (title, author, isbn, quantity, available_quantity, book_id))
            conn.commit()
            return True, "Book updated successfully"
        except Exception as e:
            return False, str(e)
        finally:
            if conn:
                cursor.close()
                conn.close()
