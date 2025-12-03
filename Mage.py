import random

from Character import Character

class Mage(Character): #mais forte especialmente
    def atk(self, enemy):
        self.damage = random.randint(1, 100)
        #atacando
        if enemy.defense > self.damage:
            print("O inimigo boqueou seu ataque!")
            return enemy.energia
        else:
            if enemy.defense == 0:
                print("O inimigo escolheu defesa especial, Ataque direto!")
            enemy.energia = enemy.energia - (self.damage - enemy.defense)
            print(f"Dano causado: {self.damage - enemy.defense}")
            if enemy.energia <= 0:
                print("Voce venceu!")
                exit()
            return enemy.energia
        
    
    def block(self, enemy):
        self.defense = random.randint(1, 100)
        #defendendo
        if self.defense > enemy.damage:
            print("Voce bloqueou o ataque inimigo!")
            return self.energia
        else:
            if enemy.damage == 0:
                print("O inimigo escolheu ataque especial, Ataque direto!")
            self.energia = self.energia - (enemy.damage - self.defense)
            print(f"Dano recebido: {enemy.damage - self.defense}")
            if self.energia <= 0:
                print("Voce perdeu!")
                exit()
            return self.energia

    def sp_atk(self, enemy):
        self.spdamage = random.randint(1, 100)
        self.spdamage += 25 #mago possui ataque especial adicional
        self.energia -= 15
        #ataque especial
        if enemy.spdefense > self.spdamage:
            print("O inimigo boqueou seu ataque especial!")
            return enemy.energia
        else:
            if enemy.spdefense == 0:
                print("O inimigo escolheu defesa normal, Ataque direto!")
            enemy.energia = enemy.energia - (self.spdamage - enemy.spdefense)
            print(f"Dano causado: {self.spdamage - enemy.spdefense}")
            if enemy.energia <= 0:
                print("Voce venceu!")
                exit()
            return enemy.energia

    def sp_block(self, enemy):
        self.spdefense = random.randint(1, 100)
        #defendendo especial
        if self.spdefense > enemy.spdamage:
            print("Voce bloqueou o ataque especial do inimigo!")
            return self.energia
        else:
            if enemy.spdamage == 0:
                print("O inimigo escolheu ataque normal, Ataque direto!")
            self.energia = self.energia - (enemy.spdamage - self.spdefense)
            print(f"Dano recebido: {enemy.spdamage - self.spdefense}")
            if self.energia <= 0:
                print("Voce perdeu!")
                exit()
            return self.energia
    
    def enemy(self):
        self.defense = 0
        self.damage = 0

        self.spdefense = 0
        self.spdamage = 0
        op = random.randint(1, 2)
        if op == 1:
            self.damage = random.randint(1, 100)
            self.defense = random.randint(1, 100)
        elif op == 2:
            self.spdamage = random.randint(1, 100)
            self.spdefense = random.randint(1, 100)