from abc import ABC, abstractmethod

class Character(ABC):
    def __init__(self, nome = "Padrao", energia = 100, damage = 0, defense = 0, spdamage = 0, spdefense = 0):
        self.nome = nome
        self.energia = energia
        self.damage = damage
        self.defense = defense
        self.spdamage = spdamage
        self.spdefense = spdefense
    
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

    @abstractmethod
    def enemy():
        pass