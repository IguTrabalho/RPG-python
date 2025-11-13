from abc import ABC, abstractmethod
import random

class Personagem(ABC):
    def __init__(self, nome, energia):
        self.nome = nome
        self.energia = energia
    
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
    def atk():
        damage = random.randint(0, 100)
        enemy.energia - damage
    
    def block():
        pass

    def sp_atk():
        pass

    def sp_block():
        pass

player = Warrior("Rit", 100)
enemy = Mage("Diabo Gay", 40)

player.atk()
print(enemy.energia)