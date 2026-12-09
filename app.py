from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "coffee-rating-secret-key"

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "coffee.db"


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS coffees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT NOT NULL,
            emoji TEXT NOT NULL
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS ratings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            coffee_id INTEGER NOT NULL,
            rating INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5),
            FOREIGN KEY (coffee_id) REFERENCES coffees(id)
        )
    """)

    coffee_count = connection.execute(
        "SELECT COUNT(*) FROM coffees"
    ).fetchone()[0]

    if coffee_count == 0:
        coffees = [
            ("Espresso", "Strong, rich coffee with a bold flavour.", "☕"),
            ("Cappuccino", "Espresso topped with steamed milk and foam.", "🥛"),
            ("Latte", "Smooth espresso blended with steamed milk.", "🧋"),
            ("Mocha", "Coffee combined with chocolate and milk.", "🍫"),
            ("Americano", "Espresso diluted with hot water.", "☕")
        ]

        connection.executemany("""
            INSERT INTO coffees (name, description, emoji)
            VALUES (?, ?, ?)
        """, coffees)

    connection.commit()
    connection.close()


@app.route("/")
def home():
    connection = get_db_connection()

    coffees = connection.execute("""
        SELECT
            coffees.id,
            coffees.name,
            coffees.description,
            coffees.emoji,
            ROUND(AVG(ratings.rating), 1) AS average_rating,
            COUNT(ratings.id) AS total_ratings
        FROM coffees
        LEFT JOIN ratings ON coffees.id = ratings.coffee_id
        GROUP BY coffees.id
        ORDER BY coffees.id
    """).fetchall()

    connection.close()
    return render_template("index.html", coffees=coffees)


@app.route("/rate", methods=["POST"])
def rate_coffee():
    coffee_id = request.form.get("coffee_id", type=int)
    rating = request.form.get("rating", type=int)

    if coffee_id is None or rating is None or not 1 <= rating <= 5:
        flash("Please select a rating from 1 to 5 stars.")
        return redirect(url_for("home"))

    connection = get_db_connection()

    coffee = connection.execute(
        "SELECT id FROM coffees WHERE id = ?",
        (coffee_id,)
    ).fetchone()

    if coffee is None:
        connection.close()
        flash("Coffee item not found.")
        return redirect(url_for("home"))

    connection.execute(
        "INSERT INTO ratings (coffee_id, rating) VALUES (?, ?)",
        (coffee_id, rating)
    )

    connection.commit()
    connection.close()

    flash("Your rating has been saved!")
    return redirect(url_for("home"))


if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)