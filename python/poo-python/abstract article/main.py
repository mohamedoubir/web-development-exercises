from livre import Livre
from vetement import Vetement
from jouet import Jouet

livre = Livre("Le Petit Prince", 3)
prix_livre = livre.calculer_prix()
print(f"{livre.nom} x{livre.quantite} : {prix_livre}€")
assert prix_livre == 30, f"Erreur Livre: attendu 30€, obtenu {prix_livre}€"

vetement = Vetement("T-shirt", 2, 4)
prix_vetement = vetement.calculer_prix()
print(f"{vetement.nom} (taille {vetement.taille}) x{vetement.quantite} : {prix_vetement}€")
assert prix_vetement == 96, f"Erreur Vetement: attendu 96€, obtenu {prix_vetement}€"

jouet = Jouet("Puzzle", 3, 6, 2)
prix_jouet = jouet.calculer_prix()
print(f"{jouet.nom} ({jouet.age_min}-{jouet.age_max} ans) x{jouet.quantite} : {prix_jouet}€")
assert prix_jouet == 16, f"Erreur Jouet: attendu 16€, obtenu {prix_jouet}€"

print("\nTous les tests ont réussi!")
