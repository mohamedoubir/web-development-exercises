from livre import Livre
from DVD import DVD
from Catalogue import Catalogue

livr=Livre("les mesirables",200,3,"victor hugo")
dvd=DVD("voyage",234,4,"Karim Bensaid",120)
print(livr.afficher_details())
print(dvd.afficher_details())


f=Catalogue()
f.ajouter_produit(livr)
f.ajouter_produit(dvd)
print(f.calculer_valeur_totale())
print(f.calculer_prix_moyen())
print(f.rechercher_par_titre("les mesirables"))
f.rechercher_produits_rupture()

