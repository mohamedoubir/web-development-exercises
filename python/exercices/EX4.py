#EX1


t1=[2,3,5]
t2=[8,7,6]
s=0
for i in range(3):
    for j in range(3):
        s=s+t1[i]*t2[j]
print(f"la somme est {s}")


#EX2

m=[
    [2,7,8],
    [3,5,0]
]
ma=m[0][0]
mi=m[0][0]

for i in range(2):
    for j in range(3):
        if m[i][j]<mi:
            mi=m[i][j]
        if m[i][j]>ma:
            ma=m[i][j]
print(f"le max {ma} le min {mi}")

#EX3

n=8
c=0
for i in range(1,10):
    c=c*10+i
    r=c*n+i
    print(f"{c} * {n} + {i} = {r}")

a=[1,4,5,8,6,0,9,8,0,4,3]
print(a)
k=int(input("entre un nombre "))
for i in a:
    if i==k:
        a.remove(i)
print(a)

p=int(input("entre un nombre "))
for i in range(p,0,-1):
    if p%2==0:
        p=p/2
        print(p)
    else:
        p=3*p+1
        print(p)


#EX4

m=[
    [1,6,5,8],
    [4,5,6,0],
    [7,0,9,5],
    [3,5,6,4]
   ]
s=0
for i in range(4):
    for j in range(4):
        if i==j:
            s=s+m[i][j]
print(m)
print(s)



#EX5

nes=1
net=19
for k in range(10):
    for i in range(nes):
        print(" ",end="")
    for j in range(net):
        print("*",end="")
    print()
    nes+=1
    net-=2



#EX6

a=[]
b=[]
n=10
import random
for i in range(n):
    a.append(random.randint(1,100))
    b.append(a)
for i in range (n):
    for j in range(0,n-1-i):
        if b[i][j]>b[i][j+1]:
            b[i][j],b[i][j+1]=b[i][j+1],b[i][j]
print(b)


