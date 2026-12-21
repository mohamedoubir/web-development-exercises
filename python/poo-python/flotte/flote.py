from Vehicule1 import Vehicule
class flote:
    def __init__(self,nom):
        self.vehicule=[]
        self.nom=nom
    def ajouter_vehicule(self,vehicule):
        if vehicule:
            self.vehicule.append(vehicule)
        else:
            print("error")
    def cout_total_entretien(self):
        stotal=0
        for vehicule in self.vehicule:
            stotal+=vehicule.cout_entretien_annuel() 
        return f"le cou total de toutes les vehicules est : {stotal}"
        
    def consommation_total(self,distance):
        consommation_totale=0
        for consommation in self.vehicule:
            consommation_totale+=consommation.calculer_consommation(distance)
        return f" la consommation totale est : {consommation_totale}"
    
    def  vehicule_plus_economique(self,distance):
        mini=self.vehicule[0]
        for vehicules in self.vehicule:
            if vehicules.calculer_consommation(distance)<=mini.calculer_consommation(distance):
                mini=vehicules
        return f" la vehicule a le minimum consommation : {mini}"
    def valeur_totale_ttc(self):
        total_ttc=0
        for ttc in self.vehicule:
            total_ttc+=ttc.prix_ttc()
        return f"le ttc total est : {total_ttc}"
    def rapport_flotte(self,c):


        return f"le nom est {self.nom} LE NOMBRE DE VEHICULE {len(self.vehicule)}  {self.consommation_total(500)}  {self.cout_total_entretien()}  {self.valeur_totale_ttc()}"
    
    def __len__ (self):
        return len(self.vehicule)