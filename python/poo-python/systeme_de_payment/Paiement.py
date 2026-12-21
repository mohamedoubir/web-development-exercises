class Paiement:
    def __init__(self, montant:float,reference:str):
        self._montant=montant
        self._reference=reference
        self._statut="en_attente"
    def get_montant(self):
        return self._montant
    
    def get_refernce(self):
        return self._reference
    
    def get_statut(self):
        return self._statut
    
    def set_statut(self,statut):
        self._statut=statut

    def set_reference(self,reference):
        self._reference=reference
    
    def set_montant(self,montant):
        self._montant=montant

    def valider(self,code_verification=None):
        if code_verification==None:
            self._statut="valider"
            return f"paiment de {self._montant} DH validee reference{self._reference} "
        else:
            return f"paiment de {self._montant} DH validee avec code {code_verification} reference {self._reference}"
    def  calculer_montant_net(self):
        return self._montant