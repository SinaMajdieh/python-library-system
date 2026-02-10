from repositories.author_repository import AuthorRepository
from models.author import Author
from repositories.category_repository import CategoryRepository
from models.category import Category
from repositories.book_repository import BookRepository
from models.book import Book
from repositories.book_author_repository import BookAuthorRepository
from models.book import Book
from repositories.book_copy_repository import BookCopyRepository
from models.book_copy import BookCopy
from repositories.member_repository import MemberRepository
from models.member import Member
from database.init_db import initialize_database

def seed_database():
    """Populates the database with some initial data for testing."""
    print("Seeding database with initial data...")

    # 1. Add Authors
    author_1 = AuthorRepository.add(Author(first_name="Robert", last_name="C. Martin", biography="Uncle Bob"))
    author_2 = AuthorRepository.add(Author(first_name="Martin", last_name="Fowler", biography="Software Architect"))

    # 2. Add Category (assuming it exists from init_db, but we add it manually here)
    category = Category("Programming")
    category = CategoryRepository.add(category=category)
    
    # 3. Add Books (We need category_id=1, let's use direct SQL for seeding category for simplicity)  
    book_1 = BookRepository.add(Book(
        title="Clean Code: A Handbook of Agile Software Craftsmanship",
        publication_year=2008,
        pages=464,
        category_id=category.category_id
    ))
    
    # 4. Link Authors to Book 1
    BookAuthorRepository.add(book_1.book_id, author_2.author_id)
    
    # 5. Add Copies for Book 1
    BookCopyRepository.add(BookCopy(book_id=book_1.book_id, status='Available'))
    BookCopyRepository.add(BookCopy(book_id=book_1.book_id, status='Available'))

    # 6. Add Member
    m1 = MemberRepository.add(Member(first_name="Ali", last_name="Ahmadi", email="ali@example.com", status="Active"))
    
    print("Database seeded successfully!")
    print(f"Test Member ID: {m1.member_id}, Test Book Copy ID: 1")


def init_db(args):
    print("Initializing database...")
    initialize_database()
    print("Database initialized")

    if args.seed:
        from main import seed_database
        seed_database()
