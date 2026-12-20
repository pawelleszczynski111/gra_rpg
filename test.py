from characters import *
from items import *

player = Player("Geralt")

sword = Weapon("Miecz", 4)
potion = Potion()

player.inventory.append(sword)
player.inventory.append(potion)

player.use_item()