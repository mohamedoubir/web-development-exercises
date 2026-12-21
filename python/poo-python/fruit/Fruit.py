class Fruit:
    def __init__(self,nom, categorie, prix_kg):
        self.nom=nom
        self.categorie=categorie
        self.prix=prix_kg
        self.__info=(nom,categorie,prix_kg)
    def get_nom(self):
        return self.nom
    def get_category(self):
        return self.categorie
    def get_prix(self):
        return self.prix
    
    def __str__(self):
        return f"{self.nom} ({self.categorie}) {self.prix}"
    
f=Fruit("banae","fruit",12)

print(f)



