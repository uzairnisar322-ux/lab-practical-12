import pyodbc

def get_db_connection():
    try:
        connection_string = (
            r'DRIVER={ODBC Driver 17 for SQL Server};'
            r'SERVER=localhost;' # Adjusted to use the default instance
            r'DATABASE=library_db;'
            r'Trusted_Connection=yes;' # Use Windows Authentication
        )
        conn = pyodbc.connect(connection_string)
        return conn
    except Exception as e:
        print(f"Error connecting to SQL Server: {e}")
        return None

def dict_fetchone(cursor):
    if cursor.description is None:
        return None
    columns = [column[0] for column in cursor.description]
    row = cursor.fetchone()
    if row:
        return dict(zip(columns, row))
    return None

def dict_fetchall(cursor):
    if cursor.description is None:
        return []
    columns = [column[0] for column in cursor.description]
    rows = cursor.fetchall()
    return [dict(zip(columns, row)) for row in rows]
