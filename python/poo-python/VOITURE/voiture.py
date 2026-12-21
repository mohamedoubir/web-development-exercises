class voiture:
    nom_concessionnaire="ahmed khald"
    nombre_voitures=0
    nombre_ventes=0
    def __init__(self,marque,modele,anne,prix):
        self.__marque=marque
        self.__modele=modele
        self.__anne=anne
        self.__prix=prix
        self.__disponible=True
        self.nombre_voitures+=1
        
    def get_marque(self):
        return self.__marque
    def get_modele(self):
        return self.__modele
    def get_anne(self):
        return self.__anne
    def get_prix(self):
        return self.__prix
    def get_disponible(self):
        return self.__disponible

    def afficher_details(self)->str :
        return f"marque : {self.__marque} , modele : {self.__modele} , anne : {self.__anne} , prix : {self.__prix} , disponible :  {self.__disponible}"
    def marquer_comme_vendue(self):
        self.__disponible=False
        self.nombre_ventes+=1
        return f"le voiture {self.get_marque()} est vendue "
    def get_nombre_voitures(self):
        return self.nombre_voitures
    def get_nombre_ventes(self) :
        return self.nombre_voitures
class Vendeur:
    def __init__(self,nom):
        self.__nom=nom
        self.voiture_assignee=None
    def get_nom(self):
        return self.__nom
    def vendre_voiture(self,voiture):
        if self.get_disponible():
            if self.voiture_assignee is None:
                self.voiture_assignee=voiture
            else:
                return f" depart de vendre "
        else:
            return self.marquer_comme_vendue()
    def afficher_vente(self,voiture):
        if self.voiture_assignee is None:
            return self.voiture_assignee.afficher_details()
        else:
            return f"auquin voiture vendu "
    
        
voiture1=voiture("bmw","bmwx",2016,1236546)
Vendeur1=Vendeur("ahmed")

voiture1.afficher_details()




