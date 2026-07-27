from colorama import Fore


class GameMap:

    def __init__(self):

        self.locations = {

            "Village": {
                "north": "Forest",
                "east": "Shop",
                "south": None,
                "west": None
            },

            "Forest": {
                "north": "Cave",
                "south": "Village",
                "east": None,
                "west": None
            },

            "Cave": {
                "north": "Mountain",
                "south": "Forest",
                "east": None,
                "west": None
            },

            "Mountain": {
                "north": "Castle",
                "south": "Cave",
                "east": None,
                "west": None
            },

            "Castle": {
                "north": "Temple",
                "south": "Mountain",
                "east": None,
                "west": None
            },

            "Temple": {
                "north": None,
                "south": "Castle",
                "east": None,
                "west": None
            },

            "Shop": {
                "north": None,
                "south": None,
                "east": None,
                "west": "Village"
            }
        }

    def show_location(self, player):

        print(Fore.CYAN)
        print("=" * 40)
        print("CURRENT LOCATION")
        print("=" * 40)
        print(player.location)
        print("=" * 40)

    def show_paths(self, player):

        place = self.locations[player.location]

        print(Fore.YELLOW)
        print("Available Paths")

        for direction, location in place.items():

            if location:
                print(f"{direction.title()} -> {location}")

    def move(self, player):

        self.show_paths(player)

        direction = input("\nMove (north/south/east/west): ").lower()

        place = self.locations[player.location]

        if direction not in place:
            print("Invalid Direction")
            return

        if place[direction] is None:
            print("You cannot go that way.")
            return

        player.location = place[direction]

        print(Fore.GREEN)
        print(f"You arrived at {player.location}")