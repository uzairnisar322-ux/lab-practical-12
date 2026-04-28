IF DB_ID('library_db') IS NULL
    CREATE DATABASE library_db;
GO

USE library_db;
GO

IF OBJECT_ID('users', 'U') IS NULL
CREATE TABLE users (
    id INT IDENTITY(1,1) PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'admin'
);
GO

IF OBJECT_ID('books', 'U') IS NULL
CREATE TABLE books (
    id INT IDENTITY(1,1) PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    author VARCHAR(255) NOT NULL,
    isbn VARCHAR(20) UNIQUE NOT NULL,
    quantity INT NOT NULL DEFAULT 1,
    available_quantity INT NOT NULL DEFAULT 1
);
GO

IF OBJECT_ID('members', 'U') IS NULL
CREATE TABLE members (
    id INT IDENTITY(1,1) PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20) NOT NULL,
    registration_date DATE NOT NULL
);
GO

IF OBJECT_ID('lending', 'U') IS NULL
CREATE TABLE lending (
    id INT IDENTITY(1,1) PRIMARY KEY,
    book_id INT NOT NULL,
    member_id INT NOT NULL,
    lend_date DATE NOT NULL,
    due_date DATE NOT NULL,
    return_date DATE NULL,
    FOREIGN KEY (book_id) REFERENCES books(id),
    FOREIGN KEY (member_id) REFERENCES members(id)
);
GO

IF OBJECT_ID('fines', 'U') IS NULL
CREATE TABLE fines (
    id INT IDENTITY(1,1) PRIMARY KEY,
    lending_id INT NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    paid BIT DEFAULT 0,
    FOREIGN KEY (lending_id) REFERENCES lending(id)
);
GO

-- Insert a default admin user (password: admin123 -> SHA-256 hash)
IF NOT EXISTS (SELECT 1 FROM users WHERE username = 'admin')
BEGIN
    INSERT INTO users (username, password_hash, role) 
    VALUES ('admin', '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9', 'admin');
END
GO
