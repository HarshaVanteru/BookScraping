import os
import csv
import sqlite3
from typing import List, Dict


# ---------------------------------
# Ensure output directory exists
# ---------------------------------
def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


# ---------------------------------
# Save CSV
# ---------------------------------
def save_to_csv(books: List[Dict], out_dir: str) -> str:
    ensure_dir(out_dir)
    csv_path = os.path.join(out_dir, "books.csv")

    if not books:
        return csv_path

    fieldnames = [
        "title",
        "price",
        "availability",
        "rating",
        "product_url",
        "upc",
        "category",
        "description",
    ]

    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for book in books:
            row = {key: book.get(key, "") for key in fieldnames}
            writer.writerow(row)

    print(f"[INFO] CSV saved → {csv_path}")
    return csv_path


# ---------------------------------
# Save SQLite
# ---------------------------------
def save_to_sqlite(books: List[Dict], out_dir: str) -> str:
    ensure_dir(out_dir)
    db_path = os.path.join(out_dir, "books.sqlite")

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            price REAL,
            availability INTEGER,
            rating INTEGER,
            product_url TEXT UNIQUE,
            upc TEXT,
            category TEXT,
            description TEXT
        )
        """
    )

    insert_query = """
        INSERT OR IGNORE INTO books
        (title, price, availability, rating, product_url, upc, category, description)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """

    for book in books:
        cursor.execute(
            insert_query,
            (
                book.get("title", ""),
                book.get("price", 0.0),
                book.get("availability", 0),
                book.get("rating", 0),
                book.get("product_url", ""),
                book.get("upc", ""),
                book.get("category", ""),
                book.get("description", ""),
            ),
        )

    conn.commit()
    conn.close()

    print(f"[INFO] SQLite saved → {db_path}")
    return db_path