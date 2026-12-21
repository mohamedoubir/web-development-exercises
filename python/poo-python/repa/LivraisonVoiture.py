from TypeLivraison import TypeLivraison
class LivraisonVoiture(TypeLivraison):
    def __init__(self, nom_livreur, trafic_dense):
        self.nom_livreur = nom_livreur
        self.trafic_dense = trafic_dense
        
    def calculer_temps(self, distance):
        if self.trafic_dense:
            vitesse = 20
        else:
            vitesse = 40
        return (distance / vitesse) * 60
        
    def calculer_cout(self, distance):
        return (distance * 1) + 3
        
    def afficher_info(self, distance):
        temps = self.calculer_temps(distance)
        cout = self.calculer_cout(distance)
        if self.trafic_dense:
            trafic_str="dense"
        else:
            trafic_str="fluide"
        print(f"[EN VOITURE] Livreur: {self.nom_livreur}, Distance: {distance}km, Temps: {temps:.0f}min, Coût: {cout:.1f}€, Trafic: {trafic_str}")