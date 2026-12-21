from Vehicule1 import Vehicule
class  Camion(Vehicule):
    consommation_base = 25.0 
    def __init__(self, marque, modele, annee, prix_ht, kilometrage,charge_max_tonnes ):
        super().__init__(marque, modele, annee, prix_ht, kilometrage)
        self.charge_max_tonnes=charge_max_tonnes
    def calculer_consommation(self,distance):
        return distance*Camion.consommation_base/100
    def cout_entretien_annuel(self):
        return 2000 + (self.kilometrage * 0.05) + (self.charge_max_tonnes * 150)
    def calculer_cout_livraison(self,distance, poids_tonnes):
        return Camion.consommation_base * 1.8 + poids_tonnes * 12
    def afficher_info(self):
        return super().afficher_info() + f"charge max tonnes {self.charge_max_tonnes}"
    
    