import json
import os


SAVE_FILE = "saves/save.json"


def save_game(player):
    """Save player data to a JSON file."""

    os.makedirs("saves", exist_ok=True)

    data = {
        "name": player.name,
        "level": player.level,
        "exp": player.exp,
        "health": player.health,
        "max_health": player.max_health,
        "mana": player.mana,
        "max_mana": player.max_mana,
        "attack": player.attack,
        "defense": player.defense,
        "gold": player.gold,
        "weapon": player.weapon,
        "armor": player.armor,
        "inventory": player.inventory,
        "location": player.location
    }

    with open(SAVE_FILE, "w") as file:
        json.dump(data, file, indent=4)

    print("\nGame Saved Successfully!\n")


def load_game(player):
    """Load player data from a JSON file."""

    if not os.path.exists(SAVE_FILE):
        print("\nNo saved game found!\n")
        return False

    with open(SAVE_FILE, "r") as file:
        data = json.load(file)

    player.name = data["name"]
    player.level = data["level"]
    player.exp = data["exp"]

    player.health = data["health"]
    player.max_health = data["max_health"]

    player.mana = data["mana"]
    player.max_mana = data["max_mana"]

    player.attack = data["attack"]
    player.defense = data["defense"]

    player.gold = data["gold"]

    player.weapon = data["weapon"]
    player.armor = data["armor"]

    player.inventory = data["inventory"]

    player.location = data["location"]

    print("\nGame Loaded Successfully!\n")

    return True