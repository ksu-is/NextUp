
import sqlite3
from pathlib import Path
from contextlib import closing

# Store the database in the NextUp folder
DB_PATH = Path(__file__).parent / "nextup.db"


# Create the database and load saved games
def load_games():
    with closing(sqlite3.connect(DB_PATH)) as connection:
        with connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS games (
                    id INTEGER PRIMARY KEY,
                    title TEXT NOT NULL,
                    genre TEXT NOT NULL,
                    platform TEXT NOT NULL,
                    status TEXT NOT NULL
                )
            """)

            connection.row_factory = sqlite3.Row

            rows = connection.execute("""
                SELECT title, genre, platform, status
                FROM games
                ORDER BY id
            """).fetchall()

            return [dict(row) for row in rows]


# Save the current game library
def save_games(games):
    with closing(sqlite3.connect(DB_PATH)) as connection:
        with connection:
            connection.execute("DELETE FROM games")

            connection.executemany("""
                INSERT INTO games (title, genre, platform, status)
                VALUES (:title, :genre, :platform, :status)
            """, games)