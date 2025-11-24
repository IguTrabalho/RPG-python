import random

from Character import Character

class Warrior(Character): #mais forte fisicamente
    def atk(self, enemy):
        self.damage = random.randint(0, 100)
        self.damage += 15 #guerreiro possui ataque adicional
        #atacando
        if enemy.defense > self.damage:
            print("O inimigo boqueou seu ataque!")
            return enemy.energia
        else:
            enemy.energia = enemy.energia - (self.damage - enemy.defense)
            if enemy.energia <= 0:
                print("Voce venceu!")
                exit()
            return enemy.energia
        
    
    def block(self, enemy):
        self.defense = random.randint(0, 100)
        #defendendo
        if self.defense > enemy.damage:
            print("Voce bloqueou o ataque inimigo!")
            return self.energia
        else:
            self.energia = self.energia - (enemy.damage - self.defense)
            if self.energia <= 0:
                print("Voce perdeu!")
                exit()
            return self.energia

    def sp_atk(self, enemy):
        self.spdamage = random.randint(0, 100)
        #ataque especial
        if enemy.spdefense > self.spdamage:
            print("O inimigo boqueou seu ataque especial!")
            return enemy.energia
        else:
            enemy.energia = enemy.energia - (self.spdamage - enemy.spdefense)
            if enemy.energia <= 0:
                print("Voce venceu!")
                exit()
            return enemy.energia

    def sp_block(self, enemy):
        self.spdefense = random.randint(0, 100)
        #defendendo especial
        if self.spdefense > enemy.spdamage:
            print("Voce bloqueou o ataque especial do inimigo!")
            return self.energia
        else:
            self.energia = self.energia - (enemy.spdamage - self.spdefense)
            if self.energia <= 0:
                print("Voce perdeu!")
                exit()
            return self.energia