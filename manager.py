from book import Book
from file_handler import read_books, save_books, write_books

class LibraryManager:

    def add_book(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")

        book = Book(book_id, title, author)
        save_books(str(book))

        print("Book Added Successfully")

    def view_books(self):
        books = read_books()

        print("\nBOOK RECORDS")
        print("-" * 40)

        for book in books:
            print(book.strip())

    def search_book(self):
        book_id = input("Enter Book ID: ")

        books = read_books()

        for book in books:
            if book.startswith(book_id + ","):
                print("\nBook Found")
                print(book.strip())
                return

        print("Book Not Found")

    def issue_book(self):
        book_id = input("Enter Book ID to Issue: ")

        books = read_books()
        updated = []

        for book in books:
            data = book.strip().split(",")

            if data[0] == book_id:
                data[3] = "Issued"
                book = ",".join(data) + "\n"

            updated.append(book)

        write_books(updated)

        print("Book Issued Successfully")

    def return_book(self):
        book_id = input("Enter Book ID to Return: ")

        books = read_books()
        updated = []

        for book in books:
            data = book.strip().split(",")

            if data[0] == book_id:
                data[3] = "Available"
                book = ",".join(data) + "\n"

            updated.append(book)

        write_books(updated)

        print("Book Returned Successfully")

    def delete_book(self):
        book_id = input("Enter Book ID to Delete: ")

        books = read_books()

        updated = []

        for book in books:
            if not book.startswith(book_id + ","):
                updated.append(book)

        write_books(updated)

        print("Book Deleted Successfully")