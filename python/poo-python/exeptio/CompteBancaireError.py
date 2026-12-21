class CompteBancaireError(Exception):
    def __init__(self, message):
        super().__init__(message)
    pass
class SoldeInsuffisantError(CompteBancaireError):
    def __init__(self, message):
        super().__init__(message)
    pass
class MontantInvalideError(CompteBancaireError):
    def  __init__(self, message):
        super().__init__(message)
    pass
class CompteBancaire:
    def __init__(self,numero,titulaire,solde_initial=0):
        self.numero=numero
        self.titulaire=titulaire
        self.solde_initial=solde_initial

    def deposer(self,montant):
        if montant<0:
            raise MontantInvalideError("montant négatif ou nul a été fourni pour une opération")
        else:
            self.solde_initial+=montant
            return f"le montant est deposer"

    def  retirer(self,montant):
        if montant<0:
            raise MontantInvalideError("montant négatif ou nul a été fourni pour une opération")
        elif self.solde_initial<=montant :
            raise SoldeInsuffisantError("retrait est impossible car le solde est insuffisant")
        else:
            self.solde_initial-=montant
            return f"le montant est retirer avec succes"

    def  afficher_infos(self):
        return f" {self.titulaire}  &#{self.numero}  {self.solde_initial}"
    
com=CompteBancaire("344325","ahmed",0)

try:
    print(com.deposer(1))
    print(com.retirer(100))
except (SoldeInsuffisantError , MontantInvalideError ) as c:
    print(c)

print(com.afficher_infos())