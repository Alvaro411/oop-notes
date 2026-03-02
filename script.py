# create the hero class
class Hero:
    def __innit__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack
        self.is_alive = True

    def __str__(self):
        return f"Hero Data: name: {self.name}, attack: {self.attack}, health: {self.health}, is alive: {self.is_alive}"

#making 3 unique heros with the same blueprint "hero"

hero_aria = Hero(name="Aria", health=100, attack=25)
hero_leia = Hero(name="Leia", health=150, attack=50)
hero_worf = Hero(name="Worf", health=175, attack=38)

print(hero_aria.name)
print(hero_aria.health)
print(hero_aria.attack)
print(hero_aria.is_alive)

hero_aria.is_alive = False
print(hero_aria.is_alive)

class Monster:
    def __init__(self, name: str, type: str, health: int):
        self.name = name
        self.type = type
        self.health = health

monster1 = Monster("Drako", "demi god", 9999999999999)
monster2 = Monster("Frostbite", "bad-shroom", 1)

print(monster1.name, monster1.type, monster1.health)
print(monster2.name, monster2.type, monster2.health)