import sqlite3
import os

DB_FOLDER = "database"
DB_FILE = os.path.join(DB_FOLDER, "game.db")


class Database:

    def __init__(self):

        os.makedirs(DB_FOLDER, exist_ok=True)

        self.conn = sqlite3.connect(DB_FILE)
        self.cursor = self.conn.cursor()

        self.create_tables()

    def create_tables(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS leaderboard(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            player_name TEXT NOT NULL,
            level INTEGER,
            gold INTEGER,
            score INTEGER
        )
        """)

        self.conn.commit()

    def save_score(self, player):

        score = (
            player.level * 100
            + player.gold
            + player.attack
            + player.defense
        )

        self.cursor.execute(
            """
            INSERT INTO leaderboard
            (player_name, level, gold, score)
            VALUES (?, ?, ?, ?)
            """,
            (
                player.name,
                player.level,
                player.gold,
                score
            )
        )

        self.conn.commit()

        print("Score saved successfully!")

    def get_leaderboard(self):

        self.cursor.execute("""
        SELECT player_name, level, gold, score
        FROM leaderboard
        ORDER BY score DESC
        LIMIT 10
        """)

        return self.cursor.fetchall()

    def close(self):

        self.conn.close()