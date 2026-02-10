-- ============================================================================
-- Library Management System - Database Schema (7 Tables)
-- ============================================================================
-- Clean slate: Drop existing tables in reverse dependency order
DROP TABLE IF EXISTS loans;
DROP TABLE IF EXISTS book_copies;
DROP TABLE IF EXISTS book_authors;
DROP TABLE IF EXISTS books;
DROP TABLE IF EXISTS categories;
DROP TABLE IF EXISTS authors;
DROP TABLE IF EXISTS members;

-- Enable foreign key constraints (important for SQLite)
PRAGMA foreign_keys = ON;

-- ============================================================================
-- 1. AUTHORS TABLE
-- ============================================================================
-- Stores author information with biographical details
-- Relationships: Many-to-Many with books (via book_authors junction table)
-- ============================================================================
CREATE TABLE authors (
    author_id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    biography TEXT,
    birth_date DATE,
    nationality VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================================
-- 2. CATEGORIES TABLE
-- ============================================================================
-- Organizes books into categories
-- Relationships: One-to-Many with books
-- ============================================================================
CREATE TABLE categories (
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================================
-- 3. BOOKS TABLE
-- ============================================================================
-- Stores book metadata (represents the "idea" of a book, not physical copies)
-- One book can have multiple physical copies
-- Relationships: Many-to-Many with authors, One-to-Many with book_copies
-- ============================================================================
CREATE TABLE books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(300) NOT NULL,
    publication_year INTEGER,
    pages INTEGER,
    description TEXT,
    category_id INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (category_id) REFERENCES categories(category_id) ON DELETE SET NULL
);

-- ============================================================================
-- 4. BOOK_AUTHORS JUNCTION TABLE
-- ============================================================================
-- Handles Many-to-Many relationship between books and authors
-- Allows: books with multiple authors, authors with multiple books
-- ============================================================================
CREATE TABLE book_authors (
    book_id INTEGER NOT NULL,
    author_id INTEGER NOT NULL,
    PRIMARY KEY (book_id, author_id),
    FOREIGN KEY (book_id) REFERENCES books(book_id) ON DELETE CASCADE,
    FOREIGN KEY (author_id) REFERENCES authors(author_id) ON DELETE CASCADE
);

-- ============================================================================
-- 5. BOOK_COPIES TABLE
-- ============================================================================
-- Tracks physical inventory - individual book copies
-- Each copy has its own status and location
-- Relationships: Many-to-One with books
-- ============================================================================
CREATE TABLE book_copies (
    copy_id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id INTEGER NOT NULL,
    acquisition_date DATE DEFAULT CURRENT_DATE,
    location VARCHAR(100),
    status VARCHAR(20) DEFAULT 'Available',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (book_id) REFERENCES books(book_id) ON DELETE CASCADE,
    CHECK (status IN ('Available', 'Borrowed', 'Lost'))
);

-- ============================================================================
-- 6. MEMBERS TABLE
-- ============================================================================
-- Stores library patron information and membership status
-- Relationships: One-to-Many with loans
-- ============================================================================
CREATE TABLE members (
    member_id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20),
    membership_date DATE DEFAULT CURRENT_DATE,
    status VARCHAR(20) DEFAULT 'Active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CHECK (status IN ('Active', 'Inactive'))
);

-- ============================================================================
-- 7. LOANS TABLE
-- ============================================================================
-- Tracks book borrowing transactions (core circulation table)
-- Records who borrowed what, when borrowed, and when due
-- Relationships: Many-to-One with book_copies and members
-- ============================================================================
CREATE TABLE loans (
    loan_id INTEGER PRIMARY KEY AUTOINCREMENT,
    copy_id INTEGER NOT NULL,
    member_id INTEGER NOT NULL,
    loan_date DATE DEFAULT CURRENT_DATE,
    due_date DATE NOT NULL,
    return_date DATE,
    status VARCHAR(20) DEFAULT 'Active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (copy_id) REFERENCES book_copies(copy_id) ON DELETE CASCADE,
    FOREIGN KEY (member_id) REFERENCES members(member_id) ON DELETE CASCADE,
    CHECK (status IN ('Active', 'Returned', 'Overdue', 'Lost'))
);

-- ============================================================================
-- PERFORMANCE INDEXES
-- ============================================================================
-- Speed up common queries on frequently searched/filtered columns

-- Authors: Search by name
CREATE INDEX idx_authors_name ON authors(last_name, first_name);

-- Books: Search by title and category filtering
CREATE INDEX idx_books_title ON books(title);
CREATE INDEX idx_books_category ON books(category_id);

-- Book Copies: Find available copies and copies of specific books
CREATE INDEX idx_book_copies_status ON book_copies(status);
CREATE INDEX idx_book_copies_book ON book_copies(book_id);

-- Book Authors: Lookup books by author
CREATE INDEX idx_book_authors_author ON book_authors(author_id);

-- Members: Login/lookup by email, filter by status
CREATE INDEX idx_members_email ON members(email);
CREATE INDEX idx_members_status ON members(status);
CREATE INDEX idx_members_name ON members(last_name, first_name);

-- Loans: Member history, active loans, overdue tracking
CREATE INDEX idx_loans_member ON loans(member_id);
CREATE INDEX idx_loans_copy ON loans(copy_id);
CREATE INDEX idx_loans_status ON loans(status);
CREATE INDEX idx_loans_due_date ON loans(due_date);

-- ============================================================================
-- END OF SCHEMA
-- ============================================================================
