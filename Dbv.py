CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    login TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    name TEXT NOT NULL,
    role TEXT DEFAULT 'user',        
    created_at TEXT DEFAULT CURRENT_TIMESTAMP  
);



INSERT INTO users (login, password, name, role) VALUES
('admin', '000', 'Администратор', 'admin'),
('vasia', '111', 'Вася', 'user'),
('vera', '222', 'Вера', 'user');