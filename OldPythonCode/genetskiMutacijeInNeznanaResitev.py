import random
random.seed()
import math

#formula:
def formula(a, b):
    vrednost=120*a-a**2-b**1.7
    return vrednost

#meja a: vedno daj meje*1000 za vecno natancnost
minA=1
maxA=120
minA=minA*1000
maxA=maxA*1000

#meja b:
minB=1
maxB=10
minB=minB*1000
maxB=maxB*1000

###naredi zacetno populacijo
populacija=10000

#stevilo gen za testirat:
genmax=1000

class Dekle(object):
    def __init__(self, stNogic, kile, ocena):
        self.stNogic=stNogic
        self.kile=kile
        self.ocena=ocena
        
dekleta=[]


for i in range(populacija): #naredi populacijo deklet pa jim da stNogic in kile
    stNogic=random.randint(minA,maxA)
    kile=random.randint(minB,maxB)
    stNogic=stNogic/1000.000
    kile=kile/1000.000
    ocena=formula(stNogic, kile)
    dekleta.append((Dekle(stNogic,kile,ocena)))

    
#for i in range(len(dekleta)):
#               print dekleta[i].visina, dekleta[i].starost,dekleta[i].vrednostvis,dekleta[i].vrednoststar


###vrednotenje

def vrednotenje(kaj):
    #enacba: y=math.pi*stNogic**2*kile/6.0
    povprOcena=0.0
    for i in range(len(kaj)):
        povprOcena=povprOcena+kaj[i].ocena
    povprOcena=povprOcena/(len(kaj)*1.0)
    return povprOcena

povprOcena=vrednotenje(dekleta) #tu shrani ono, kar returna, isto ime pac


###devanje dobrih v svojo skupino za seksat

def delitev(gen):
    dobraDekleta=[]

    for i in range(len(gen)):
        #isce minimum
        #if gen[i].ocena<=povprOcena:
        if gen[i].ocena>=povprOcena: #isce maksimum
            dobraDekleta.append(gen[i])

    for i in range(int(populacija/20)): #doda 5% random deklet, kar so kao mutacije v populaciji
        stNogic=random.randint(minA,maxA)
        kile=random.randint(minB,maxB)
        stNogic=stNogic/1000.000
        kile=kile/1000.000
        ocena=formula(stNogic, kile)
        dobraDekleta.append((Dekle(stNogic,kile,ocena)))
    return dobraDekleta
dobraDekleta=delitev(dekleta)


#for i in range(len(dobraDekleta)):
#    print dobraDekleta[i].vrednostvis,dobraDekleta[i].vrednoststar

###seksanje
def seksanje(dobraDekleta):
    novaDekleta=[]

    for i in range(populacija):
        naklucna1=random.randint(0,len(dobraDekleta)-1)
        naklucna2=random.randint(0,len(dobraDekleta)-1)
        stNogic=dobraDekleta[naklucna1].stNogic
        kile=dobraDekleta[naklucna2].kile
        ocena=formula(stNogic, kile)
        novaDekleta.append((Dekle(stNogic,kile, ocena)))
    return novaDekleta

gen=1
while gen < genmax+1:
###novo seksanje in vrednotenje
    novaDekleta=seksanje(dobraDekleta)
    povprOcena=vrednotenje(novaDekleta)
    if gen%10==0:
        print ("Povprecna ocena: ", povprOcena, "Gen: ", gen)
        beta=[0.0,0.0,0.0]
        for i in range(len(novaDekleta)):
            if novaDekleta[i].ocena>=beta[2]:
                beta[0]=novaDekleta[i].stNogic
                beta[1]=novaDekleta[i].kile
                beta[2]=novaDekleta[i].ocena
        print ("Najboljsa v generaciji: " ,beta)
    gen=gen+1
###nova delitev populacije
    dobraDekleta=delitev(novaDekleta)


#izpis najboljse
alfa=[0.0,0.0,0.0]
for i in range(len(novaDekleta)):
    if novaDekleta[i].ocena>=alfa[2]:
        alfa[0]=novaDekleta[i].stNogic
        alfa[1]=novaDekleta[i].kile
        alfa[2]=novaDekleta[i].ocena
print (alfa)
