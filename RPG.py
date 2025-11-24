from Warrior import Warrior
from Mage import Mage

rodada = 1

print("--RPG--\n")
print("Escolha seu personagem: ")
print("0 - Encerrar jogo  /  1 - Guerreiro   /   2 - Mago")
op = int(input(""))

if op == 1:
    player = Warrior()
    enemy = Mage("Digy bot", 100, 50, 50, 50, 50)

    player.nome = input("Insira o nome do seu personagem: ")

    while True:
        
        if rodada % 2 != 0:
            print("Rodade de ataque")
            print("1 - Ataque  /  2 - Ataque especial: ")
            op == int(input(""))

            if op == 1:
                enemy.energia = player.atk(enemy)

            elif op == 2:
                enemy.energia = player.sp_atk(enemy)
    
        else:
            print("Rodade de defesa")
            print("1 - Defesa  /  2 - Defesa especial: ")
            op == int(input(""))

            if op == 1:
                player.energia = player.block(enemy)

            elif op == 2:
                player.energia = player.sp_block(enemy)

        print(f"Enemy life: {enemy.energia}")
        print(f"Your life: {player.energia}")
        
        rodada += 1


elif op == 2:
    print("Teste")

 
else:
    print("Opcao invalida")