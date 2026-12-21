class Seance:
    def __init__(self, nom: str, capacite: int, instructeur: str):
        self._info = (nom, capacite, instructeur)
        self._inscrits = 0 

    def get_nom(self) -> str:
        return self._info[0] 

    def get_capacite(self) -> int:
        return self._info[1]

    def get_instructeur(self) -> str:
        return self._info[2] 
    
    def __str__(self) -> str:
        return f"{self.get_nom()} ({self.get_instructeur()}) - {self.get_capacite()} places" 

    def inscrire(self):
        if self._inscrits >= self.get_capacite():
            raise ValueError(f"Erreur : La capacité maximale de {self.get_capacite()} places est atteinte pour la séance {self.get_nom()}.") 
        self._inscrits += 1 