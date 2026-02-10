from models.book import Book
from models.author import Author
from models.member import Member
from models.loan import Loan
from models.category import Category

MODEL_REGISTRY = {
    "books": Book,
    "authors": Author,
    "members": Member,
    "loans": Loan,
    "categories": Category
}