import random
from colorama import Fore


def battle(player, enemy):

    print(Fore.RED)
    print("=" * 45)
    print(f"A wild {enemy.name} appeared!")
    print("=" * 45)

    while player.is_alive() and enemy.is_alive():

        print()
        print("=" * 40)
        print(f"{player.name}: {player.health}/{player.max_health}")
        print(f"{enemy.name}: {enemy.health}/{enemy.max_health}")
        print("=" * 40)

        print("1. Attack")
        print("2. Heavy Attack")
        print("3. Magic Attack")
        print("4. Heal")
        print("5. Escape")

        choice = input("Choose: ")

        # Normal Attack
        if choice == "1":

            damage = random.randint(player.attack - 3,
                                    player.attack + 5)

            if random.randint(1, 100) <= 15:
                damage *= 2
                print(Fore.YELLOW + "Critical Hit!")

            enemy.take_damage(damage)

            print(f"You dealt {damage} damage.")

        # Heavy Attack
        elif choice == "2":

            if random.randint(1, 100) <= 60:

                damage = random.randint(
                    player.attack + 10,
                    player.attack + 20
                )

                enemy.take_damage(damage)

                print(Fore.GREEN)
                print("Heavy Attack Successful!")

            else:

                print(Fore.RED)
                print("Heavy Attack Missed!")

        # Magic
        elif choice == "3":

            if player.mana >= 15:

                player.mana -= 15

                damage = random.randint(30, 50)

                enemy.take_damage(damage)

                print(Fore.BLUE)
                print("Magic Spell Cast!")

            else:

                print(Fore.RED)
                print("Not enough mana!")

        # Heal
        elif choice == "4":

            player.heal()

        # Escape
        elif choice == "5":

            if random.randint(1, 100) <= 50:
                print("You escaped!")
                return False
            else:
                print("Escape failed!")

        else:
            print("Invalid Choice")
            continue

        # Enemy Turn
        if enemy.is_alive():

            damage = enemy.attack_player()

            player.take_damage(damage)

            print(Fore.RED)
            print(f"{enemy.name} attacked!")
            print(f"You lost {damage} HP.")

    if player.is_alive():

        print(Fore.GREEN)
        print("=" * 45)
        print("Enemy Defeated!")
        print("=" * 45)

        player.gain_gold(enemy.gold)
        player.gain_exp(enemy.exp)

        print(f"+{enemy.gold} Gold")
        print(f"+{enemy.exp} XP")

        return True

    print(Fore.RED)
    print("Game Over!")

    return False