from book import Book
from file_handler import save_book, load_books

class LibraryManager:

    def add_book(self, book_id, title, author):
        book = Book(book_id, title, author)
        save_book(book)

    def get_all_books(self):
        return load_books()