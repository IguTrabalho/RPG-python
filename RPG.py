from abc import ABC, abstractmethod
import random

class Personagem(ABC):
    def __init__(self, nome, energia, damage, defense):
        self.nome = nome
        self.energia = energia
        self.damage = damage
        self.defense = defense
    
    @abstractmethod
    def atk():
        pass
    
    @abstractmethod
    def block():
        pass

    @abstractmethod
    def sp_atk():
        pass

    @abstractmethod
    def sp_block():
        pass

class Mage(Personagem): #mais forte especialmente
    def atk():
        pass
    
    def block():
        pass

    def sp_atk():
        pass

    def sp_block():
        pass

class Warrior(Personagem): #mais forte fisicamente
    def atk(self, enemy):
        self.damage = random.randint(0, 100)
        #atacando
        if enemy.defense > self.damage:
            print("O inimigo boqueou seu ataque!")
            return enemy.energia
        else:
            return enemy.energia - (self.damage - enemy.defense)
        
    
    def block(self, enemy):
        self.defense = random.randint(1, 100)
        #defendendo
        if self.defense > enemy.damage:
            print("Voce bloqueou o ataque inimigo!")
            return self.energia
        else:
            return self.energia - (enemy.damage - self.defense)

    def sp_atk():
        pass

    def sp_block():
        pass

player = Warrior("Rit", 100, 0, 0)
enemy = Mage("Diabo Gay", 100, 0, 50)


enemy.energia = player.atk(enemy)
player.energia = player.block(enemy)
print(f"Enemy life: {enemy.energia}")
print(f"Your life: {player.energia}")