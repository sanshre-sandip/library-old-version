-- Create database (if not exists) and use it
CREATE DATABASE IF NOT EXISTS library CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE library;

-- Authors
CREATE TABLE IF NOT EXISTS authors (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Publishers
CREATE TABLE IF NOT EXISTS publishers (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Categories
CREATE TABLE IF NOT EXISTS categories (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Users
CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(50) NOT NULL UNIQUE,
  email VARCHAR(50) NOT NULL UNIQUE,
  password VARCHAR(50) NOT NULL,
  has_issued BOOLEAN NOT NULL DEFAULT FALSE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Librarians
CREATE TABLE IF NOT EXISTS librarians (
  librarian_id INT AUTO_INCREMENT PRIMARY KEY,
  librarian_name VARCHAR(50) NOT NULL UNIQUE,
  password VARCHAR(100) NOT NULL UNIQUE,
  active BOOLEAN NOT NULL DEFAULT FALSE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Books (author/publisher/category reference the id fields above)
CREATE TABLE IF NOT EXISTS books (
  id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(50) NOT NULL UNIQUE,
  author INT,
  publisher INT,
  category INT,
  copies INT DEFAULT 1,
  CONSTRAINT fk_books_author FOREIGN KEY (author) REFERENCES authors(id),
  CONSTRAINT fk_books_publisher FOREIGN KEY (publisher) REFERENCES publishers(id),
  CONSTRAINT fk_books_category FOREIGN KEY (category) REFERENCES categories(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Book issue records
CREATE TABLE IF NOT EXISTS Book_issue_records (
  id INT AUTO_INCREMENT PRIMARY KEY,
  book_id INT,
  user_id INT,
  issued_by INT,
  issue_time DATETIME,
  issue_status VARCHAR(10) DEFAULT 'issued',
  CONSTRAINT fk_issue_book FOREIGN KEY (book_id) REFERENCES books(id),
  CONSTRAINT fk_issue_user FOREIGN KEY (user_id) REFERENCES users(id),
  CONSTRAINT fk_issue_librarian FOREIGN KEY (issued_by) REFERENCES librarians(librarian_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;