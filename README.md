App
from flask import Flask, render_template, request
from db import find_user

app = Flask(__name__)

@app.route('/')
def index():
    return 'Перейди на <a href="/login">/login</a>'

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')

    # Получаем aданные из формы
    login_value = request.form['login']
    password_value = request.form['password']

    # Ищем пользователя в базе
    name = find_user(login_value, password_value)

    if name:
        return f'<h1>Добро пожаловать, {name}!</h1><p>Вы успешно вошли.</p>'
    else:
        return '<h1>Ошибка</h1><p>Неверный логин или пароль.</p><a href="/login">Попробовать снова</a>'

if __name__ == '__main__':
    app.run(debug=True)






bd.py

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



        login









        <!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Вход</title>
</head>
<body>
    <h2>Вход в систему</h2>

    <form method="POST">
        <p>
            Логин:<br>
            <input type="text" name="login" required>
        </p>
        <p>
            Пароль:<br>
            <input type="password" name="password" required>
        </p>
        <button type="submit">Войти</button>
    </form>
</body>
</html>











ДБивер


CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    login TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    name TEXT NOT NULL
);

INSERT INTO users (login, password, name) VALUES
('admin', '000', 'Администратор'),
('vasia', '111', 'Вася'),
('vera', '222', 'Вера');