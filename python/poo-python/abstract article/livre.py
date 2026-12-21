from article import Article

class Livre(Article):
    def __init__(self, nom, quantite=1):
        super().__init__(nom, quantite)
        self.prix_unitaire = 10

    def calculer_prix(self):
        return self.prix_unitaire * self.quantite
