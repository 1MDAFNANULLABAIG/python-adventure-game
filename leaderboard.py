from colorama import Fore
from database import Database


class Leaderboard:

    def __init__(self):
        self.db = Database()

    def show(self):

        data = self.db.get_leaderboard()

        print(Fore.CYAN)
        print("=" * 65)
        print("🏆 TOP 10 PLAYERS")
        print("=" * 65)

        if not data:
            print("No scores found.")
            print("=" * 65)
            return

        print(
            f"{'Rank':<6}"
            f"{'Player':<20}"
            f"{'Level':<10}"
            f"{'Gold':<10}"
            f"{'Score':<10}"
        )

        print("-" * 65)

        rank = 1

        for player in data:

            print(
                f"{rank:<6}"
                f"{player[0]:<20}"
                f"{player[1]:<10}"
                f"{player[2]:<10}"
                f"{player[3]:<10}"
            )

            rank += 1

        print("=" * 65)

    def save(self, player):
        self.db.save_score(player)

    def close(self):
        self.db.close()