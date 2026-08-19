FILE_NAME = "books.txt"

def read_books():
    try:
        with open(FILE_NAME, "r") as file:
            return file.readlines()
    except FileNotFoundError:
        return []

def save_books(book):
    with open(FILE_NAME, "a") as file:
        file.write(book + "\n")

def write_books(books):
    with open(FILE_NAME, "w") as file:
        file.writelines(books)