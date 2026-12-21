from Vehicule1 import Vehicule
class moto(Vehicule):
    consommation_base = 4.0 

    def __init__(self, marque, modele, annee, prix_ht, kilometrage,cylindree):
        super().__init__(marque, modele, annee, prix_ht, kilometrage)
        self.cylindree=cylindree

    def calculer_consommation(self,distance):
        return  distance * (moto.consommation_base + self.cylindree/500) / 100
     
    def cout_entretien_annuel(self):
        return 400 +  (self.kilometrage* 0.015)
    
    def est_sportive(cylindree):
        if cylindree>600:
            return True
        else:
            return f"le motor pas sportife"
    def afficher_info(self):
        return super().afficher_info() + f" cylindree {self.cylindree}"
    

    