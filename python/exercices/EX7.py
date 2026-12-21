#EX1

for i in range (4):
    for j in range (0,9,1):
        print(" ",end=" ")
    for j in range (0,5,1):
        print("*",end=" ")
    print()

#EX2

nes=12
net=1
for i in range(0,7,1):
    for j in range (1,nes,1):
        print(" ",end=" ")
    
        
    for i in range (0,net,1 ):
        print("*",end=" ")
    for j in range (1,nes,1):
        print(" ",end=" ")
    print()
    if i == 3:
        nes=nes-1
        net=net+1
    nes=nes-1
    net=net+2
    if i >3:
        nes=9
        net=7


#EX3

nes=9
net=3
for i in range(6):
    for j in range(1,nes,1):
        print(" ",end=" ")
    for j in range(0,net,1):
        print("*",end=" ")
    for j in range (1,2,1):
        print(" ",end=" ")
    for j in range(0,net,1):
        print("*",end=" ")
    print()
        




    
        