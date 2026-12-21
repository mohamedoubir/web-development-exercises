
from produit import Produit
class Livre(Produit):
    def __init__(self, titre, prix, quantite,auteur):
        super().__init__(titre, prix, quantite)
        self.__auteur=auteur
    
    def afficher_details(self):
        return f"{self.get_titre()} ecris par {self.__auteur} | prix est {self.get_prix()}dh | qt est {self.get_quantite()}"
    
    def  calculer_valeur_stock(self):
        return 34
