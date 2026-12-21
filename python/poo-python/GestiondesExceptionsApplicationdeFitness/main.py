from Seance import Seance
from paiement import Paiement

if __name__ == "__main__":

    yoga = Seance("Yoga", 15, "Sofia")
    crossfit = Seance("CrossFit", 10, "Ahmed")
    natation = Seance("Natation", 20, "Marie")
    
    print(yoga)
    print(crossfit)
    print(natation)
    
    try:
        for i in range(10):
            yoga.inscrire()
        print("10 personnes inscrites avec succès.")
    except ValueError as e:
        print(e)

    try:
        for i in range(10):
            yoga.inscrire()
    except ValueError as e:
        print(e)

    donnees_paiements = {
        "Alice": 299,
        "Bob": 799,
        "Carlos": 2499
    }
    
    gestion_paiement = Paiement(donnees_paiements)
    gestion_paiement.afficher_paiements()

    try:
        gestion_paiement.traiter_paiement("Alice", 299)
    except KeyError as e:
        print(e)

    try:
        gestion_paiement.traiter_paiement("Bob", "Sept Cent Quatre-Vingt-Dix-Neuf")
    except KeyError as e:
        print(e)

    gestion_paiement.sauvegarder_journal()

    for action in gestion_paiement.journal:
        print(action)