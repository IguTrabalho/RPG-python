import random

from Character import Character

class Warrior(Character): #mais forte fisicamente
    def atk(self, enemy):
        self.damage = random.randint(0, 100)
        #atacando
        if enemy.defense > self.damage:
            print("O inimigo boqueou seu ataque!")
            return enemy.energia
        else:
            return enemy.energia - (self.damage - enemy.defense)
        
    
    def block(self, enemy):
        self.defense = random.randint(0, 100)
        #defendendo
        if self.defense > enemy.damage:
            print("Voce bloqueou o ataque inimigo!")
            return self.energia
        else:
            return self.energia - (enemy.damage - self.defense)

    def sp_atk(self, enemy):
        self.spdamage = random.randint(0, 100)
        #ataque especial
        if enemy.spdefense > self.spdamage:
            print("O inimigo boqueou seu ataque especial!")
            return enemy.energia
        else:
            return enemy.energia - (self.spdamage - enemy.spdefense)

    def sp_block(self, enemy):
        self.spdefense = random.randint(0, 100)
        #defendendo especial
        if self.spdefense > enemy.spdamage:
            print("Voce bloqueou o ataque especial do inimigo!")
            return self.energia
        else:
            return self.energia - (enemy.spdamage - self.spdefense)