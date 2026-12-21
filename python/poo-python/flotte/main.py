from flote import flote
from moto import moto
from Vehicule1 import Vehicule
from Voiture1 import Voiture
from camion import Camion


Voiture1=Voiture("bmw","dsx",2023,5000,3000,6)
Voiture2=Voiture("DACIA","dC",2015,1000,7000,6)
camion1=Camion("MITS","fors",1999,458880,4000,15)
moto1=moto("yamaha","Y23",2025,4567,100,200)
flote1=flote("Flotte Logistique Nord")
flote1.ajouter_vehicule(Voiture1)
flote1.ajouter_vehicule(Voiture2)
flote1.ajouter_vehicule(camion1)
flote1.ajouter_vehicule(moto1)

print(Voiture2.__str__())
print(Voiture1.__str__())
print(camion1.__str__())
print(moto1.__str__())
print("*"*100)

print(Voiture1.calculer_consommation( 500))
print(Voiture2.calculer_consommation( 500))
print(camion1.calculer_consommation( 500))
print(moto1.calculer_consommation( 500))
print("*"*100)

print(flote1.vehicule_plus_economique(500))
Voiture1.calculer_consommation(500)
Voiture2.calculer_consommation(500)
camion1.calculer_consommation(500)
moto1.calculer_consommation(500)
print(flote1.rapport_flotte(500))
print("*"*100)
Vehicule.modifier_tva(0.10)

print(flote1.rapport_flotte(500))

