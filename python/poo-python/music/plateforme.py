class Plateforme:
    def __init__(self, nom): # [cite: 22]
        self.nom = nom
        self.utilisateurs = []

    def inscrire_utilisateur(self, utilisateur): # [cite: 22]
        self.utilisateurs.append(utilisateur)

    def verifier_acces_hors_ligne(self, identifiant): # [cite: 23]
        # Logique de recherche et affichage
        pass

    def afficher_statistiques(self): # [cite: 24]
        # Logique de comptage par type
        pass

    def autoriser_lecture(self, identifiant, nb_appareils): # [cite: 25]
        # Logique de vérification
        pass