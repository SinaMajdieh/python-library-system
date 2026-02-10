from repositories.book_repository import BookRepository


def list_(args):
    books = BookRepository.list_all()
    for book in books:
        print(book)
    