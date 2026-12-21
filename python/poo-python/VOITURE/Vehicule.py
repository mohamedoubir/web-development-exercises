class Vehicule:
    v=[]
    def __init__(self,marque,model,anne):
        self.__marque=marque
        self.__model=model
        self.__anne=anne
    def __del__(self):
        return f"hello"
    def get_marque(self):
        return self.__marque
    def get_model(self):
        return self.__model
    def get_anne(self):
        return self.__anne
    def set_marque(self,marque):
        self.__marque=marque
    def set_model(self,model):
        self.__model=model
    def set_anne(self,anne):
        self.__anne=anne
    def afficher_details(self):
        return f" marque | {self.get_marque()} model | {self.get_model} anne | {self.get_anne}"
    def modifier_vehicule(self):
        return f"new marque {self.set_marque} new model {self.set_model()}  new anne {self.set_anne}"
    

v1=Vehicule("kongo","dc",2012)
print(v1.afficher_details())

del v1
print(v1.afficher_details())