from database import Database
from player import Player

db = Database()

player = Player("Afnan")

player.level = 5
player.gold = 300

db.save_score(player)

print(db.get_leaderboard())

db.close()