

class  Catalogue:
    def __init__(self):
        self.__produits=[]

    def ajouter_produit(self,produit):
        self.__produits.append(produit)
        return f"produit ajouter avec success"
    def calculer_valeur_totale(self):
        total=0
        for value in  self.__produits:
            total +=value.calculer_valeur_stock()

        return f"total est {total}"
    def calculer_prix_moyen(self):
        total=0
        for value in  self.__produits:
            total +=value.calculer_valeur_stock()
        return total/2
    def rechercher_par_titre(self,titre):
        for value in  self.__produits:
            if value.get_titre()==titre:
                return f"voici le produit ==> {value.afficher_details()}"
        else:
            return f" le produit pas trouve "
     
    def rechercher_produits_rupture(self,seuil):
        for value in  self.__produits:
            if value.get_quantite() < seuil:
                print(value.afficher_details())
        else:
            print("produit pas trouvee")