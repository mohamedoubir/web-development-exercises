from article import Article

class Jouet(Article):
    def __init__(self, nom, age_min, age_max, quantite=1):
        super().__init__(nom, quantite)
        self.prix_unitaire = 5
        self.age_min = age_min
        self.age_max = age_max
        self.supplement_age = 1

    def calculer_prix(self):
        tranche_age = self.age_max - self.age_min
        return (self.prix_unitaire + self.supplement_age * tranche_age) * self.quantite
