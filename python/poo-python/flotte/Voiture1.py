from Vehicule1 import Vehicule
class Voiture(Vehicule):
    consommation_base = 6.5

    def __init__(self, marque, modele, annee, prix_ht, kilometrage,nombre_places=5):
        super().__init__(marque, modele, annee, prix_ht, kilometrage)
        self.nombre_places=nombre_places

    def calculer_consommation(self, distance):
        return distance * Voiture.consommation_base / 100
    
    def cout_entretien_annuel(self):
        return  800 + (self.kilometrage * 0.02)
    
    def  afficher_info(self):
        return super().afficher_info() + f"nombre de place {self.nombre_places}"

    
