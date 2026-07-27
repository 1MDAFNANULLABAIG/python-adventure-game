from colorama import Fore, init

from player import Player
from map import GameMap
from story import Story
from inventory import Inventory
from quests import QuestManager
from shop import shop
from save_load import save_game, load_game
from leaderboard import Leaderboard
from achievements import AchievementManager

init(autoreset=True)


class Game:

    def __init__(self):

        print(Fore.CYAN)
        print("=" * 60)
        print("        MYSTIC QUEST RPG")
        print("=" * 60)

        name = input("Enter your player name: ")

        self.player = Player(name)

        self.map = GameMap()

        self.story = Story()

        self.inventory = Inventory(self.player)

        self.quest_manager = QuestManager(self.player)

        self.leaderboard = Leaderboard()

        self.achievement_manager = AchievementManager()

        self.chapter = 1

    def main_menu(self):

        while True:

            print(Fore.YELLOW)
            print("\n" + "=" * 50)
            print("MAIN MENU")
            print("=" * 50)

            print("1. Start Adventure")
            print("2. Player Status")
            print("3. Inventory")
            print("4. Quests")
            print("5. Shop")
            print("6. Save Game")
            print("7. Load Game")
            print("8. Leaderboard")
            print("9. Achievements")
            print("10. Exit")

            choice = input("\nChoose: ")

            if choice == "1":
                self.start_adventure()

            elif choice == "2":
                self.player.show_status()

            elif choice == "3":
                self.inventory.show()

            elif choice == "4":
                self.quest_manager.show()

            elif choice == "5":
                shop(self.player)

            elif choice == "6":
                save_game(self.player)

            elif choice == "7":
                load_game(self.player)

            elif choice == "8":
                self.leaderboard.show()

            elif choice == "9":
                self.achievement_manager.show()

            elif choice == "10":

                print(Fore.GREEN)
                print("Thank you for playing!")

                self.leaderboard.close()

                break

            else:
                print("Invalid Choice")

    def start_adventure(self):

        print(Fore.GREEN)
        print("\nAdventure Started!\n")

        self.story.play(self.chapter)

        self.map.show_location(self.player)

        print("\nUse the map to explore the world.")