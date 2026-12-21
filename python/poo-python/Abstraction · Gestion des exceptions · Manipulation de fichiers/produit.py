from abc import ABC ,abstractmethod

class Produit (ABC):
    def __init__(self, titre, prix, quantite ):
        super().__init__()
        self.disponible=True
        self.__titre=titre
        self.__prix=prix
        self.__quantite=quantite
    def get_titre(self):
        return self.__titre

    def get_prix(self):
        return self.__prix

    def get_quantite(self):
        return self.__quantite

    @abstractmethod
    def afficher_details():
        pass
    
    @abstractmethod
    def  calculer_valeur_stock():
        pass