from colorama import Fore


class Quest:

    def __init__(self, title, target, reward_gold, reward_exp):

        self.title = title
        self.target = target
        self.progress = 0
        self.reward_gold = reward_gold
        self.reward_exp = reward_exp
        self.completed = False

    def update(self):

        if self.completed:
            return

        self.progress += 1

        if self.progress >= self.target:
            self.completed = True

    def show(self):

        print(Fore.MAGENTA)
        print("=" * 40)
        print("QUEST")
        print("=" * 40)

        print(self.title)

        print(f"{self.progress}/{self.target}")

        if self.completed:
            print("Completed")
        else:
            print("In Progress")

        print("=" * 40)


class QuestManager:

    def __init__(self, player):

        self.player = player

        self.quests = [

            Quest(
                "Defeat 3 Forest Monsters",
                3,
                100,
                80
            ),

            Quest(
                "Defeat 5 Cave Monsters",
                5,
                200,
                150
            )
        ]

    def enemy_defeated(self):

        for quest in self.quests:

            if not quest.completed:

                quest.update()

                if quest.completed:

                    print(Fore.GREEN)
                    print("Quest Completed!")

                    self.player.gold += quest.reward_gold
                    self.player.gain_exp(quest.reward_exp)

    def show(self):

        for quest in self.quests:
            quest.show()