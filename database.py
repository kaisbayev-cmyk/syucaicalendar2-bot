import sqlite3

def init_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            birth_date TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_user(user_id, birth_date):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("REPLACE INTO users (user_id, birth_date) VALUES (?, ?)", (user_id, birth_date))
    conn.commit()
    conn.close()

def get_all_users():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT user_id, birth_date FROM users")
    users = cursor.fetchall()
    conn.close()
    return users