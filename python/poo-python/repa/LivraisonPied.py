from TypeLivraison import TypeLivraison
class LivraisonPied(TypeLivraison):
    def __init__(self, nom_livreur):
        self.nom_livreur = nom_livreur
        
    def calculer_temps(self, distance):
        return (distance / 5) * 60
        
    def calculer_cout(self, distance):
        return distance * 2
        
    def afficher_info(self, distance):
        temps = self.calculer_temps(distance)
        cout = self.calculer_cout(distance)
        print(f"[À PIED] Livreur: {self.nom_livreur}, Distance: {distance}km, Temps: {temps:.0f}min, Coût: {cout:.1f}€")