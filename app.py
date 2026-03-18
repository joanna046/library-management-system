from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

# 🔹 Initialize Database
def init_db():
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    # Create table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        genre TEXT,
        status TEXT
    )
    """)

    # Insert sample data if table is empty
    cursor.execute("SELECT COUNT(*) FROM books")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO books (title, author, genre, status) VALUES ('Clean Code', 'Robert Martin', 'Technology', 'available')")
        cursor.execute("INSERT INTO books (title, author, genre, status) VALUES ('The Hobbit', 'J.R.R. Tolkien', 'Fantasy', 'available')")
        cursor.execute("INSERT INTO books (title, author, genre, status) VALUES ('Atomic Habits', 'James Clear', 'Self-help', 'borrowed')")

    conn.commit()
    conn.close()


# 🔹 Home Route
@app.route("/")
@app.route("/")
def home():
    print("HOME FUNCTION CALLED")  # debug

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    print("BOOKS FROM DB:", books)  # 👈 AFTER fetching

    conn.close()

    return render_template("index.html", books=books)


# 🔹 Run App
if __name__ == "__main__":
    init_db()
    app.run(debug=True)