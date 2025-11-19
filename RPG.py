from Warrior import Warrior
from Mage import Mage


player = Warrior("Rit")
enemy = Mage("Diabo Gay", 100, 50, 50, 50, 50)



print("--RPG--\n")
print("Escolha seu personagem: ")
print("1 - Guerreiro   /   2 - Mago")
op = int(input(""))
print("\t")



enemy.energia = player.atk(enemy)
player.energia = player.block(enemy)

enemy.energia = player.sp_atk(enemy)
player.energia = player.sp_block(enemy)

print(f"Enemy life: {enemy.energia}")
print(f"Your life: {player.energia}")