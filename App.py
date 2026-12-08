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

    # Получаем данные из формы
    login_value = request.form['login']
    password_value = request.form['password']

    # Ищем пользователя в базе
    user = find_user(login_value, password_value)

    if user:
        name, role = user
        return f'''
            <h1>Добро пожаловать, {name}!</h1>
            <p>Ваша роль: <b>{role}</b></p>
            <p>Вы успешно вошли.</p>
        '''
    else:
        return '''
            <h1>Ошибка</h1>
            <p>Неверный логин или пароль.</p>
            <a href="/login">Попробовать снова</a>
        '''

if __name__ == '__main__':
    app.run(debug=True)