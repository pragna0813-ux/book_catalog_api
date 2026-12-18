
from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# DATABASE CONNECTION
def get_db():
    conn = sqlite3.connect("books.db")
    conn.row_factory = sqlite3.Row
    return conn


# CREATE DATABASE TABLE
def create_table():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            genre TEXT,
            publicationYear INTEGER,
            availability INTEGER DEFAULT 1
        )
    """)

    conn.commit()
    conn.close()


# HOME ROUTE
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to Book Catalog API",
        "status": "Server is running"
    })


# 1. ADD BOOK
@app.route("/books", methods=["POST"])
def add_book():
    data = request.get_json()

    if not data or not data.get("title") or not data.get("author"):
        return jsonify({"error": "Title and author are required"}), 400

    conn = get_db()

    cursor = conn.execute(
        """INSERT INTO books
        (title, author, genre, publicationYear, availability)
        VALUES (?, ?, ?, ?, ?)""",
        (
            data["title"],
            data["author"],
            data.get("genre", ""),
            data.get("publicationYear"),
            data.get("availability", 1)
        )
    )

    book_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return jsonify({
        "message": "Book added successfully",
        "id": book_id
    }), 201


# 2. GET ALL BOOKS
@app.route("/books", methods=["GET"])
def get_books():
    conn = get_db()

    books = conn.execute("SELECT * FROM books").fetchall()

    conn.close()

    return jsonify([dict(book) for book in books])


# 3. GET SINGLE BOOK
@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    conn = get_db()

    book = conn.execute(
        "SELECT * FROM books WHERE id = ?",
        (book_id,)
    ).fetchone()

    conn.close()

    if book is None:
        return jsonify({"error": "Book not found"}), 404

    return jsonify(dict(book))


# 4. UPDATE BOOK
@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    data = request.get_json()

    if not data or not data.get("title") or not data.get("author"):
        return jsonify({"error": "Title and author are required"}), 400

    conn = get_db()

    cursor = conn.execute(
        """UPDATE books
        SET title = ?, author = ?, genre = ?,
        publicationYear = ?, availability = ?
        WHERE id = ?""",
        (
            data["title"],
            data["author"],
            data.get("genre", ""),
            data.get("publicationYear"),
            data.get("availability", 1),
            book_id
        )
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Book not found"}), 404

    return jsonify({"message": "Book updated successfully"})


# 5. DELETE BOOK
@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    conn = get_db()

    cursor = conn.execute(
        "DELETE FROM books WHERE id = ?",
        (book_id,)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Book not found"}), 404

    return jsonify({"message": "Book deleted successfully"})


# 6. SEARCH BOOK BY TITLE OR AUTHOR
@app.route("/books/search", methods=["GET"])
def search_books():
    search = request.args.get("q", "").strip()

    if not search:
        return jsonify({"error": "Search query is required"}), 400

    conn = get_db()

    books = conn.execute(
        """SELECT * FROM books
        WHERE title LIKE ? OR author LIKE ?""",
        (f"%{search}%", f"%{search}%")
    ).fetchall()

    conn.close()

    return jsonify([dict(book) for book in books])


# START SERVER
if __name__ == "__main__":
    create_table()
    app.run(debug=True)
