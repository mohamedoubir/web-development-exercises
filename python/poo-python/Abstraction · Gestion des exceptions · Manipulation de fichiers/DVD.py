from produit import Produit

class  DVD(Produit):
    def __init__(self, titre, prix, quantite,realisateur,duree):
        super().__init__(titre, prix, quantite)
        self.__realisateur=realisateur
        self.__duree=duree
    
    def afficher_details(self):
        return f"titre {self.get_titre()} -- prix {self.get_prix()} DH -- qt {self.get_quantite()} -- realisateur {self.__realisateur} -- duree {self.__duree} min"
    def  calculer_valeur_stock(self):
        return 100
    
