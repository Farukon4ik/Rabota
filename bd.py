import sqlite3
from pathlib import Path

# Путь к базе данных
DB_PATH = Path(__file__).parent.parent / 'database' / 'users.db'

def get_connection():
    """Открывает соединение с базой"""
    return sqlite3.connect(DB_PATH)

def find_user(login, password):
    """Ищет пользователя по логину и паролю.
    Возвращает имя, если нашёл. Иначе None."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        'SELECT name FROM users WHERE login = ? AND password = ?',
        (login, password)
    )

    row = cursor.fetchone()  # берёт одну строку
    conn.close()

    if row:
        return row[0]  # имя пользователя
    else:
        return None