from database.db import get_connection, init_db

def test_db_connection():
    init_db()
    conn = get_connection()
    assert conn is not None
    conn.close()
