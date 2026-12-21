a=int(input("enter nomber a :"))
b=int(input("enter nomber b :"))
c=int(input("enter nomber c :"))
delta=b**b-4*a*c
import math
if delta>0:
    x1=(-b+sqrt(delta))/2*a
    x2=(-b-sqrt(delta))/2*a
    print(x1,x2)
elif delta==0:
    x=-b/2*a 
else:
    print("l'equation n'admet pas de solution")    
    