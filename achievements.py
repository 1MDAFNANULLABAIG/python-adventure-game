from colorama import Fore


class Achievement:

    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.unlocked = False


class AchievementManager:

    def __init__(self):

        self.achievements = {

            "first_blood": Achievement(
                "First Blood",
                "Defeat your first enemy."
            ),

            "rich": Achievement(
                "Treasure Hunter",
                "Collect 500 Gold."
            ),

            "warrior": Achievement(
                "Master Warrior",
                "Reach Level 5."
            ),

            "wizard": Achievement(
                "Mage",
                "Use Magic 20 times."
            ),

            "boss": Achievement(
                "Boss Slayer",
                "Defeat the Dark Wizard."
            ),

            "legend": Achievement(
                "Legend",
                "Reach Level 10."
            )

        }

    def unlock(self, key):

        if key in self.achievements:

            achievement = self.achievements[key]

            if not achievement.unlocked:

                achievement.unlocked = True

                print(Fore.YELLOW)
                print("=" * 50)
                print("🏆 ACHIEVEMENT UNLOCKED!")
                print("=" * 50)
                print(achievement.name)
                print(achievement.description)
                print("=" * 50)

    def check(self, player):

        if player.level >= 5:
            self.unlock("warrior")

        if player.level >= 10:
            self.unlock("legend")

        if player.gold >= 500:
            self.unlock("rich")

    def show(self):

        print(Fore.CYAN)
        print("=" * 60)
        print("ACHIEVEMENTS")
        print("=" * 60)

        for achievement in self.achievements.values():

            status = "Unlocked" if achievement.unlocked else "Locked"

            print(f"{achievement.name:<20} {status}")

        print("=" * 60)