

import random, time, os
from items import *
from characters import *

class Location:
    def __init__(self, name, description, characters, items):
        self.name = name
        self.description = description
        self.characters = characters
        self.items = items
        self.action={
            'explore': self.explore,
            'rest': self.rest,
            'leave': self.leave
        }

    def enter(self, player):
        self.player = player
        print(f'{self.name} {self.description}')

        while True:
            print('dostępne opcje')
            for option in self.action.keys():
                print('-',option)
            choice= input('Wybierz opcję')    
            while choice not in self.actions:
                print('Nieprawidłowy wybór.')
                choice= input('Wybierz opcję') 
            if self.actions[choice]():
                break

    def explore(self):
        dice_roll = Dice.roll(6)
        if dice_roll <= 3 and self.characters:
                os.system('cls')
                enemy_class = random.choice(self.characters)
                self.characters.remove(enemy_class)
                enemy = enemy_class()
                print(f"Napotykasz wroga: {enemy.name}!")
                time.sleep(1)
                self.player.fight(enemy)
                if not self.player.is_alive():
                    return True #break the loop

        elif dice_roll <= 5 and self.items:
                os.system('cls')
                item = random.choice(self.items)
                print(f"Znalazłeś przedmiot: {item.name}!")
                self.player.inventory.append(item)
                self.items.remove(item)
                time.sleep(1)

        else:
            print(random.choice(["Nic tu nie ma?", "Gwiżdże wiatr", "Cykanie świerszczy...", "Hop hop!", "Echooo!"]))    

   

    def leave(self):
        return True

    def rest(self):
        print('odpoczywasz i odnawiasz siły')
        self.player.hp = min(self.player.max_hp, self.player.hp + 20)


    
class Dice:
    @staticmethod
    def roll(sides):
        return random.randint(1, sides)


forest =Location(
    'Las',
    'Gęsty las pełen goblinów',
    [Orc, Goblin, Goblin],
    [Potion(), Weapon('Łuk', 1)]
)

cave =Location(
    'Jaskinia',
    'Ciemna jaskinia, czujesz smród okrów',
    [Orc, Orc, Goblin],
    [Potion(), Weapon('Topór', 3)]
)

village =Location(
    'Wioska',
    'Spokojna wioska, Możesz odpocząć',
    [],
    [Potion(), Potion()]
)

