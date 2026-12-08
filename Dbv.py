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