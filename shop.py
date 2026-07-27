from colorama import Fore

shop_items = {

    "1": ("Health Potion", 25),
    "2": ("Mana Potion", 35),
    "3": ("Iron Sword", 100),
    "4": ("Steel Armor", 120),
    "5": ("Magic Staff", 180)
}


def shop(player):

    while True:

        print(Fore.YELLOW)
        print("=" * 45)
        print("SHOP")
        print("=" * 45)

        print(f"Gold : {player.gold}")

        print("1. Health Potion ($25)")
        print("2. Mana Potion ($35)")
        print("3. Iron Sword (+10 Attack) ($100)")
        print("4. Steel Armor (+5 Defense) ($120)")
        print("5. Magic Staff (+20 Mana) ($180)")
        print("6. Exit")

        choice = input("Choose: ")

        if choice == "6":
            break

        if choice not in shop_items:
            print("Invalid Choice")
            continue

        item, price = shop_items[choice]

        if player.gold < price:
            print(Fore.RED + "Not enough Gold!")
            continue

        player.gold -= price

        if item == "Health Potion":
            player.inventory.append(item)

        elif item == "Mana Potion":
            player.inventory.append(item)

        elif item == "Iron Sword":
            player.attack += 10
            player.weapon = item

        elif item == "Steel Armor":
            player.defense += 5
            player.armor = item

        elif item == "Magic Staff":
            player.max_mana += 20
            player.mana = player.max_mana

        print(Fore.GREEN)
        print(f"{item} Purchased!")