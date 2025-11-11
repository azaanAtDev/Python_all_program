class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def attack(self):
        print(f"{self.name} attacks!")

    def take_damage(self, damage):
        self.health -= damage
        print(f"{self.name} has {self.health} health left")

class Warrior(Character):
    def shield(self):
        print("Shield up!")

hero = Warrior("Ali", 100)
hero.attack()
hero.shield()
hero.take_damage(20)