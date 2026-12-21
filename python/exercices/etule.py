import random

table=[]

def remplissage(t:int,start:int=0,end:int=100)->list:
    '''start  '''
    for i in range(t):
        table.append(random.randint(start,end))
    return table
t=int(input(" enter la taille de tableau"))

remplissage(t)
print(table)
