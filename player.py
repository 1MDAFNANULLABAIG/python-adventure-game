from colorama import Fore


class Player:

    def __init__(self, name):

        self.name = name

        self.level = 1
        self.exp = 0

        self.max_health = 100
        self.health = 100

        self.max_mana = 50
        self.mana = 50

        self.attack = 15
        self.defense = 5

        self.gold = 100

        self.weapon = "Wooden Sword"
        self.armor = "Leather Armor"

        self.inventory = [
            "Health Potion",
            "Health Potion"
        ]

        self.location = "Village"

    def show_status(self):

        print(Fore.CYAN)
        print("=" * 45)
        print("PLAYER STATUS")
        print("=" * 45)

        print(f"Name      : {self.name}")
        print(f"Level     : {self.level}")
        print(f"Health    : {self.health}/{self.max_health}")
        print(f"Mana      : {self.mana}/{self.max_mana}")
        print(f"Attack    : {self.attack}")
        print(f"Defense   : {self.defense}")
        print(f"Gold      : {self.gold}")
        print(f"Weapon    : {self.weapon}")
        print(f"Armor     : {self.armor}")
        print(f"Location  : {self.location}")
        print(f"XP        : {self.exp}")

        print("\nInventory")

        for item in self.inventory:
            print("-", item)

        print("=" * 45)

    def take_damage(self, damage):

        damage = max(0, damage - self.defense)

        self.health -= damage

        if self.health < 0:
            self.health = 0

    def heal(self):

        if "Health Potion" in self.inventory:

            self.inventory.remove("Health Potion")

            self.health += 50

            if self.health > self.max_health:
                self.health = self.max_health

            print(Fore.GREEN + "Potion Used!")

        else:
            print(Fore.RED + "No Potion!")

    def gain_gold(self, amount):

        self.gold += amount

    def gain_exp(self, amount):

        self.exp += amount

        while self.exp >= 100:

            self.exp -= 100

            self.level += 1

            self.max_health += 20
            self.health = self.max_health

            self.attack += 5
            self.defense += 2

            print(Fore.YELLOW)
            print("LEVEL UP!")
            print("Current Level:", self.level)

    def is_alive(self):

        return self.health > 0