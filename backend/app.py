from datetime import datetime
import sqlite3
from flask import Flask, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

DB_NAME = "quotes.db"


def init_db():
  """Initializes the SQLite database and quotes history table."""
  conn = sqlite3.connect(DB_NAME)
  cursor = conn.cursor()
  cursor.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT UNIQUE NOT NULL,
            author TEXT NOT NULL,
            fetched_at TEXT NOT NULL
        )
    """)
  conn.commit()
  conn.close()


@app.route("/api/quote", methods=["GET"])
def get_quote():
  API_URL = "https://dummyjson.com/quotes/random"
  try:
    # 2. Call external API with a timeout
    response = requests.get(API_URL, timeout=5)
    response.raise_for_status()
    data = response.json()

    quote_text = data.get("quote")
    quote_author = data.get("author", "Unknown")
    fetched_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # 6. Do not save the same quote twice (using UNIQUE constraint / check)
    try:
      cursor.execute(
          "INSERT INTO quotes (text, author, fetched_at) VALUES (?, ?, ?)",
          (quote_text, quote_author, fetched_at),
      )
      conn.commit()
    except sqlite3.IntegrityError:
      # Quote already exists in history, skip insertion
      pass

    # 4. Fetch the last 10 quotes from history
    cursor.execute(
        "SELECT text, author, fetched_at FROM quotes ORDER BY id DESC LIMIT 10"
    )
    rows = cursor.fetchall()
    conn.close()

    history = [
        {"text": row[0], "author": row[1], "fetched_at": row[2]} for row in rows
    ]

    return jsonify(
        {
            "success": True,
            "current": history[
                0
            ],  # The most recent quote (new or existing duplicate)
            "history": history,
        }
    )

  except requests.RequestException:
    # 5. If API fails, show a friendly message and keep the page working by returning history
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT text, author, fetched_at FROM quotes ORDER BY id DESC LIMIT 10"
    )
    rows = cursor.fetchall()
    conn.close()

    history = [
        {"text": row[0], "author": row[1], "fetched_at": row[2]} for row in rows
    ]

    return (
        jsonify({
            "success": False,
            "message": (
                "External quotes service is currently unavailable. Showing"
                " recent history."
            ),
            "current": history[0] if history else None,
            "history": history,
        }),
        200,
    )


if __name__ == "__main__":
  init_db()
  app.run(debug=True, port=5000)