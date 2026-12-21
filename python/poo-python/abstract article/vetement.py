from article import Article

class Vetement(Article):
    def __init__(self, nom, taille, quantite=1):
        super().__init__(nom, quantite)
        self.prix_unitaire = 20
        self.taille = taille
        self.supplement_taille = 2

    def calculer_prix(self):
        return (self.prix_unitaire + self.supplement_taille * self.taille) * self.quantite
