from colorama import init, Fore
from player import Player
from enemy import create_enemy
from battle import battle
from save_load import save_game, load_game

init(autoreset=True)

print(Fore.YELLOW + "=" * 40)
print("         MYSTIC QUEST")
print("=" * 40)

name = input("Enter your name: ")

player = Player(name)

locations = ["Forest", "Cave", "Mountain", "Castle"]

while True:

    print("\n" + "=" * 35)
    print("         MAIN MENU")
    print("=" * 35)
    print("1. View Status")
    print("2. Start Adventure")
    print("3. Save Game")
    print("4. Load Game")
    print("5. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        player.show_status()

    elif choice == "2":

        print(Fore.CYAN + "\nYour adventure begins!")

        game_completed = True

        for location in locations:

            player.location = location

            print(Fore.BLUE + f"\n========== {location.upper()} ==========")

            enemy = create_enemy(location)

            win = battle(player, enemy)

            if not win:
                print(Fore.RED + "\nAdventure Ended!")
                game_completed = False
                break

            if location == "Forest":
                print(Fore.GREEN + "You found a Sword!")
                player.add_item("Sword")
                player.score += 100

            elif location == "Cave":
                print(Fore.GREEN + "You found a Shield!")
                player.add_item("Shield")
                player.score += 150

            elif location == "Mountain":
                print(Fore.GREEN + "You found the Magic Crystal!")
                player.add_item("Magic Crystal")
                player.score += 300

            elif location == "Castle":
                print(Fore.MAGENTA + "\n👑 Dark Wizard Defeated!")
                player.score += 500

        if game_completed:

            print(Fore.GREEN)
            print("=" * 40)
            print("🏆 CONGRATULATIONS!")
            print("👑 YOU SAVED THE KINGDOM!")
            print("=" * 40)

            print(f"\nFinal Score : {player.score}")

            print("\nItems Collected:")
            if len(player.inventory) == 0:
                print("No items collected.")
            else:
                for item in player.inventory:
                    print("✓", item)

            print("\nFinal Status:")
            player.show_status()

    elif choice == "3":
        save_game(player)

    elif choice == "4":
        load_game(player)

    elif choice == "5":
        print(Fore.YELLOW + "\nThanks for playing Mystic Quest!")
        break

    else:
        print(Fore.RED + "Invalid choice! Please enter 1-5.")