class Utilisateur:
    def __init__(self, identifiant, nom, email, date_inscription):
        self._identifiant = identifiant
        self._nom = nom
        self._email = email
        self._date_inscription = date_inscription


    @property
    def identifiant(self):
        return self._identifiant
    @identifiant.setter
    def identifiant(self, value):
        self._identifiant = value


    def peut_ecouter_hors_ligne(self):
        return False 
    def peut_sauter_publicites(self):
        return False 
    def nombre_lectures_simultanees(self):
        return 1 

    def __str__(self): 
        return f"Utilisateur '{self._identifiant}' - {self._nom} ({self._email}) - Compte Gratuit"
    

