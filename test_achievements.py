from player import Player
from achievements import AchievementManager

player = Player("Afnan")

manager = AchievementManager()

player.level = 5
player.gold = 600

manager.check(player)

manager.show()