from player import Player
from leaderboard import Leaderboard

player = Player("Afnan")

player.level = 7
player.gold = 450

leaderboard = Leaderboard()

leaderboard.save(player)

leaderboard.show()

leaderboard.close()