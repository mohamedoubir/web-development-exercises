from abc import ABC, abstractmethod
class TypeLivraison(ABC):
    
    @abstractmethod
    def calculer_temps(self, distance):
        pass
        
    @abstractmethod
    def calculer_cout(self, distance):
        pass
        
    @abstractmethod
    def afficher_info(self, distance):
        pass 
