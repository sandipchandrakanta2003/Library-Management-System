FILE_NAME = "books.txt"

def save_book(book):
    with open(FILE_NAME, "a") as file:
        file.write(str(book) + "\n")

def load_books():
    books = []
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                books.append(line.strip().split(","))
    except FileNotFoundError:
        pass

    return books