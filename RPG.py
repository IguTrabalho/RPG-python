#Comentarios sobre o desenvolvimento:
#Gostei bastante de desenvolver o projeto, ainda a bastante coisa que gostaria de adicionar e mudar, porem para nao fugir muito ao enunciado da questao resolvi por nao implementar antes da entrega do projeto.
#Ex: mais personagens com caracteristicas e habilidades unicas / mais inimigos com fases e progreção

from Warrior import Warrior
from Mage import Mage

while True:

    rodada = 1

    print("--RPG--\n")
    print("Escolha seu personagem: ")
    print("0 - Encerrar jogo  /  1 - Guerreiro   /   2 - Mago  /  3 - Tutorial")
    op = int(input(""))

    if op == 0:
        print("Saindo...")
        exit()

    elif op == 1:
        player = Warrior()
        enemy = Mage("Dark mage") #deixei um nome exemplo

        player.nome = input("Insira o nome do seu personagem: ")

        while True:
        
            if rodada % 2 != 0:
                print("\n\nRodade de ataque")
                print("1 - Ataque  /  2 - Ataque especial: ")
                op = int(input(""))

                if op == 1:
                    enemy.enemy()
                    enemy.energia = player.atk(enemy)

                elif op == 2:
                    enemy.enemy()
                    enemy.energia = player.sp_atk(enemy)
    
            else:
                print("\n\nRodade de defesa")
                print("1 - Defesa  /  2 - Defesa especial: ")
                op = int(input(""))

                if op == 1:
                    enemy.enemy()
                    player.energia = player.block(enemy)

                elif op == 2:
                    enemy.enemy()
                    player.energia = player.sp_block(enemy)

            print(f"{enemy.nome} life: {enemy.energia}")
            print(f"{player.nome} life: {player.energia}")
        
            rodada += 1


    elif op == 2:
        player = Mage()
        enemy = Warrior("Dark night")

        player.nome = input("Insira o nome do seu personagem: ")

        while True:
        
            if rodada % 2 != 0:
                print("\n\nRodade de ataque")
                print("1 - Ataque  /  2 - Ataque especial: ")
                op = int(input(""))

                if op == 1:
                    enemy.enemy()
                    enemy.energia = player.atk(enemy)

                elif op == 2:
                    enemy.enemy()
                    enemy.energia = player.sp_atk(enemy)
    
            else:
                print("\n\nRodade de defesa")
                print("1 - Defesa  /  2 - Defesa especial: ")
                op = int(input(""))

                if op == 1:
                    enemy.enemy()
                    player.energia = player.block(enemy)

                elif op == 2:
                    enemy.enemy()
                    player.energia = player.sp_block(enemy)

            print(f"{enemy.nome} life: {enemy.energia}")
            print(f"{player.nome} life: {player.energia}")
        
            rodada += 1

    elif op == 3:
        print("O jogo funciona da seguinte forma:\n")
        print("Voce deve escolher seu personagem dentre os disponiveis, cada personagem possui suas caracteristicas e possuem ataques e defesas especiais\n")
        print("Voce deve escolher entre ataque/defesa tentando advinhar qual opcao seu oponente ira escolher para ter vantagem")
        print("As defesas e ataques sao baseadas em valores aleatorios de 1 a 100")
        print("Ao utilizar o ataque especial com qualquer personagem voce recebe uma penalidade de 15 pontos de dano\n")
    
        print("Caracteristicas unicas:")
        print("O guerreiro recebe um bonus de 15 pontos em seu ataque normal")
        print("O mago recebe um bonus de 25 pontos em seu ataque especial")


    else:
        print("Opcao invalida")