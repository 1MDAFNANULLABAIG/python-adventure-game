from colorama import Fore


class Inventory:

    def __init__(self, player):
        self.player = player

    def show(self):

        print(Fore.CYAN)
        print("=" * 40)
        print("INVENTORY")
        print("=" * 40)

        if not self.player.inventory:
            print("Inventory Empty")
            return

        for i, item in enumerate(self.player.inventory, start=1):
            print(f"{i}. {item}")

        print("=" * 40)

    def use_item(self):

        self.show()

        if not self.player.inventory:
            return

        try:

            choice = int(input("Choose item number: ")) - 1

            item = self.player.inventory[choice]

            if item == "Health Potion":
                self.player.heal()

            elif item == "Mana Potion":

                if self.player.mana < self.player.max_mana:

                    self.player.mana += 40

                    if self.player.mana > self.player.max_mana:
                        self.player.mana = self.player.max_mana

                    self.player.inventory.remove(item)

                    print(Fore.GREEN + "Mana Restored!")

            else:

                print("Cannot use this item.")

        except:
            print("Invalid Input")