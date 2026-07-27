import random
from colorama import Fore


class Enemy:
    def __init__(self, name, health, attack, defense, gold, exp):
        self.name = name
        self.health = health
        self.max_health = health
        self.attack = attack
        self.defense = defense
        self.gold = gold
        self.exp = exp

    def take_damage(self, damage):
        damage = max(0, damage - self.defense)
        self.health -= damage
        if self.health < 0:
            self.health = 0

    def attack_player(self):
        return random.randint(self.attack - 5, self.attack + 5)

    def is_alive(self):
        return self.health > 0


def create_enemy(location):

    enemies = {
        "Forest": [
            Enemy("Wolf", 60, 10, 2, 20, 30),
            Enemy("Goblin", 80, 12, 3, 30, 40)
        ],

        "Cave": [
            Enemy("Skeleton", 100, 16, 4, 50, 60),
            Enemy("Zombie", 120, 18, 5, 60, 70)
        ],

        "Mountain": [
            Enemy("Ice Monster", 170, 25, 8, 100, 100)
        ]
    }

    return random.choice(enemies[location])