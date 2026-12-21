from Paiement import Paiement
class paiementcarte(Paiement):
    def __init__(self, montant, reference,type_carte:str):
        super().__init__(montant, reference)
        self.__type_carte=type_carte
        self.__frais_pourcentage=2.5


    def get_type_carte(self):
        return self.__type_carte
    
    def get_frais(self):
        return self.__frais_pourcentage
    
    def set_type_carte(self,type_carte):
        self.__type_carte=type_carte

    def set_frais(self,frais):
        self.__frais_pourcentage=frais
    
    def  calculer_frais(self):
        return  (self._montant) * (self.frais_pourcentage/100)
    def  calculer_montant_net(self):
        return self.get_montant()-self.calculer_frais()
    
    def valider(self, code_verification=None):
        return super().valider(code_verification)
    
    
    