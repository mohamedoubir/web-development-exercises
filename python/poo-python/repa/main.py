from LivraisonVelo import LivraisonVelo
from LivraisonPied import LivraisonPied
from LivraisonVoiture import LivraisonVoiture

if __name__ == "__main__":
    
    livraison_ali = LivraisonPied("Ali")
    livraison_ali.afficher_info(3)
    livraison_sara = LivraisonVelo("Sara")
    livraison_sara.afficher_info(5)
    livraison_omar = LivraisonVoiture("Omar", trafic_dense=False)
    livraison_omar.afficher_info(10)
    livraison_karim = LivraisonVoiture("Karim", trafic_dense=True)
    livraison_karim.afficher_info(10)
    

    distances = [2, 4, 6, 8, 10]
    
    for dist in distances:
        pied = LivraisonPied("SimulateurPied")
        velo = LivraisonVelo("SimulateurVelo")
        voiture_fluide = LivraisonVoiture("SimulateurVoiture", trafic_dense=False)
        cout_pied = pied.calculer_cout(dist)
        cout_velo = velo.calculer_cout(dist)
        cout_voiture = voiture_fluide.calculer_cout(dist)
        if cout_pied <= cout_velo and cout_pied <= cout_voiture:
            meilleur_type = "À Pied"
            meilleur_cout = cout_pied
        elif cout_velo <= cout_pied and cout_velo <= cout_voiture:
            meilleur_type = "À Vélo"
            meilleur_cout = cout_velo
        else:
            meilleur_type = "En Voiture (Fluide)"
            meilleur_cout = cout_voiture
            
        print(f"Distance {dist}km → Meilleur choix: {meilleur_type} avec un coût de {meilleur_cout:.1f}€")