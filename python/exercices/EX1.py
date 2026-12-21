#EX1


x=int(input("enter LE PREMIER nombre  :"))
o=input("enter the operateur  :")
y=int(input("enter LA DEUXIEME nombre  :"))
if o=="+" :
    print("la somme est : ",x+y)
elif o=="*":
    print("la multiplication est : ",x*y)
elif o=="/" :
    print("la division est : ",x/y)   
elif o=="%" :
    print("le modolu est : ",x%y)    
elif o=="-":
    print("la multiplication est : ",x-y)


#EX2

nes=1
net=5
for i in range(5):
    for j in range(net,0,-1):
        print("§",end="*")
    for j in range(nes):
        print(".",end="-")
    for j in range(net,0,-1):
        print("§",end="*")
    print()

    nes=nes+2
    net=net-1


#EX3

nes=9
net=1
for i in range(5):
    for j in range(0,net,1):
        print("§",end="*")
    for j in range(nes,0,-1):
        print(".",end="-")
    for j in range(0,net,1):
        print("§",end="*")
    print()
    net=net+1
    nes=nes-2



#EX4

l=[1,34,6,4,
  [6,44,7,8],
   38,
   [36,3],
   6]
x=len(l)
print(x)

thistuple = ("apple", "banana", "cherry", "apple", "cherry")
print(thistuple)
