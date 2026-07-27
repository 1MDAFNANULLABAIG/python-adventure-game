from colorama import Fore
import time


class Story:

    def __init__(self):

        self.chapters = {

            1: {
                "title": "The Beginning",
                "text": [
                    "You wake up in a peaceful village.",
                    "The village elder asks for your help.",
                    "Dark creatures have started attacking nearby forests."
                ]
            },

            2: {
                "title": "The Dark Forest",
                "text": [
                    "The forest is silent...",
                    "You hear wolves howling.",
                    "A Goblin jumps from the bushes!"
                ]
            },

            3: {
                "title": "The Haunted Cave",
                "text": [
                    "The cave is cold and dark.",
                    "Skeleton warriors guard the entrance.",
                    "You must defeat them to continue."
                ]
            },

            4: {
                "title": "The Frozen Mountain",
                "text": [
                    "Snow covers everything.",
                    "A giant Ice Monster blocks your path.",
                    "Only the brave can continue."
                ]
            },

            5: {
                "title": "Dark Castle",
                "text": [
                    "The castle doors slowly open.",
                    "The Dark Wizard is waiting for you.",
                    "Prepare for battle!"
                ]
            },

            6: {
                "title": "The Final Temple",
                "text": [
                    "Ancient magic fills the temple.",
                    "The Demon King rises from the throne.",
                    "This is the final battle."
                ]
            }

        }

    def play(self, chapter):

        if chapter not in self.chapters:
            return

        print(Fore.MAGENTA)
        print("=" * 60)
        print(self.chapters[chapter]["title"])
        print("=" * 60)

        for line in self.chapters[chapter]["text"]:
            print(line)
            time.sleep(1.5)

        print()