from flask import Flask, render_template, request, redirect
from manager import LibraryManager

app = Flask(__name__)

manager = LibraryManager()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        book_id = request.form["book_id"]
        title = request.form["title"]
        author = request.form["author"]

        manager.add_book(book_id, title, author)

        return redirect("/books")

    return render_template("add_book.html")

@app.route("/books")
def view_books():
    books = manager.get_all_books()
    return render_template("view_books.html", books=books)

if __name__ == "__main__":
    app.run(debug=True)