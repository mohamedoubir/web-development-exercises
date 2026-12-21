from abc import ABC, abstractmethod

class Article(ABC):
    def __init__(self, nom, quantite=1):
        self.nom = nom
        self.quantite = quantite

    @abstractmethod
    def calculer_prix(self):
        pass
