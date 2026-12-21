class Vehicule:
    nombre_vehicules=0
    taux_tva=0.20

    def __init__(self,marque, modele, annee, prix_ht, kilometrage=0):
        self.marque=marque
        self.annee=annee
        self.modele=modele
        self.prix_ht=prix_ht
        self.kilometrage=kilometrage

        Vehicule.nombre_vehicules+=1
    def prix_ttc(self):
        return self.prix_ht*(1+Vehicule.taux_tva)
    def calculer_consommation(self,distance):
        return 0
    
    def cout_entretien_annuel(self):
        return 0
    def afficher_info(self):
        return f"marque: {self.marque}, modele: {self.modele}, annee: {self.annee}, kilometrage: {self.kilometrage}, km , PRIX: {self.prix_ht} "
    def __str__(self):
        return self.afficher_info()
    
    @classmethod 
    def get_nombre_vehicules(cls):
        return cls.nombre_vehicules
    
    @classmethod

    def modifier_tva(cls, nouveau_taux):
        cls.taux_tva=nouveau_taux
