import hashlib
from app.utils.db import get_db_connection, dict_fetchone
from app.models.user import User

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def login_user(username, password):
    conn = get_db_connection()
    if not conn:
        return None
    
    try:
        cursor = conn.cursor()
        pwd_hash = hash_password(password)
        query = "SELECT id, username, role FROM users WHERE username = ? AND password_hash = ?"
        cursor.execute(query, (username, pwd_hash))
        result = dict_fetchone(cursor)
        
        if result:
            return User(id=result['id'], username=result['username'], role=result['role'])
        return None
    except Exception as e:
        print(f"Login error: {e}")
        return None
    finally:
        if conn:
            cursor.close()
            conn.close()
