class plat:


    def __init__(self,nom,prix):
        self.__nom=nom
        self.__prix=prix

    def get_prix(self):
        return self.__prix
    
    def get_nom(self):
        return self.__nom
    
    def modifier_prix(self,nouveau_prix):
        if nouveau_prix>0:
            self.__prix=nouveau_prix
            return f" le nouveau prix est {self.__prix} euro"
        else:
            return f"erreur"
        
        
    def afficher_details(self):
        if self.__prix>0:
            return f"[    {self.__nom} :  {self.__prix} euro      ]"
        else:
            return f"le prix est non valide "
        

class menu:
    def __init__(self,nom_menu):
        self.__nom_menu=nom_menu
        self.__entree=None
        self.__plat_principal=None
        self.__dessert=None
        

    def definir_entree(self,plat):
        self.__entree=plat
        
    def definir_plat_principal(self,plat):
        self.__plat_principal=plat

    def definir_dessert(self,plat) :
        self.__dessert=plat
        
    def calculer_prix_total(self):
        prix=0
        if self.__dessert != None:
            prix+=self.__dessert.get_prix()

        if self.__entree != None:
            prix+=self.__entree.get_prix()

        if self.__plat_principal != None:
            prix+=self.__plat_principal.get_prix()
        self.__dessert=None
        self.__entree=None
        self.__plat_principal=None
        return f">>>      le prix total est {prix} euro"
           
    def  imprimer_carte(self):
        print(f" le menu =={self.__nom_menu}== ")
        print("---les demandes---")
        x=self.__entree.afficher_details()
        y=self.__plat_principal.afficher_details()
        z=self.__dessert.afficher_details()
        print(x,y,z)
        
plat_dessert1=plat("Crème liquide",40)
plat_entree1=plat("Salade romaine",50)
plat_plat_pricipal1=plat("tajine",100)

menu1=menu("decouverte")
menu1.definir_dessert(plat_dessert1)
menu1.definir_entree(plat_entree1)
menu1.definir_plat_principal(plat_plat_pricipal1)

menu1.imprimer_carte() 
print(menu1.calculer_prix_total())    

ptit_dej_entree = plat("Jus d'orange pressé", 15)
ptit_dej_principal = plat("Œufs brouillés et toasts", 40)
ptit_dej_dessert = plat("Croissant au beurre", 12)

menu_breakfast = menu("Petit-déjeuner Continental")
menu_breakfast.definir_entree(ptit_dej_entree)
menu_breakfast.definir_plat_principal(ptit_dej_principal)
menu_breakfast.definir_dessert(ptit_dej_dessert)

menu_breakfast.imprimer_carte()
print(menu_breakfast.calculer_prix_total())