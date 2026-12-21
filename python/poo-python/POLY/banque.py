class CompteBancaire:
    """Classe représentant un compte bancaire géré par des méthodes magiques."""


    def __init__(self, numero_compte: str, titulaire: str, solde_initial: float = 0.0):
        
        self.numero_compte = str(numero_compte)  
        self.titulaire = str(titulaire)      
        self.solde = float(solde_initial)       

  
    def __str__(self) -> str:
        
        return f"Compte {self.numero_compte}\nTitulaire {self.titulaire}\nSolde {self.solde:.2f} €" # [cite: 37, 38, 39]

    def __repr__(self) -> str:
        
        return f"CompteBancaire('{self.numero_compte}', '{self.titulaire}', {self.solde})" # [cite: 49, 51, 52]

    def __eq__(self, other) -> bool:
        return self.numero_compte == other.numero_compte

    def __lt__(self, other) -> bool:
        return self.solde < other.solde

    def __le__(self, other) -> bool:
        return self.solde <= other.solde

    def __add__(self, other):
        return self.solde + other.solde

    def __float__(self) -> float:   
        return self.solde

    def __int__(self) -> int:
        return int(self.solde)

    def __bool__(self) -> bool:
        if self.solde > 0:
            return f"le compte '{self.numero_compte}' est actif"
        else:
            return f"le compte '{self.numero_compte}' n'est pas actif"
    
CompteBancaire1=CompteBancaire("434567545","oubir",2000)
CompteBancaire2=CompteBancaire("4345545","DAWDI",4000)
print(CompteBancaire1.__eq__(CompteBancaire2))
print(CompteBancaire2.__bool__())

