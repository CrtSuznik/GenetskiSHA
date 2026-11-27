import random
random.seed()
import math

###naredi zacetno populacijo
populacija=10000

class Dekle(object):
    def __init__(self, stNogic, kile, ocena):
        self.stNogic=stNogic
        self.kile=kile
        self.ocena=ocena
        
dekleta=[]


for i in range(populacija): #naredi populacijo deklet pa jim da stNogic in kile
    stNogic=random.randint(-2500,2200)
    kile=random.randint(1000,10000)
    stNogic=stNogic/1000.000
    kile=kile/1000.000
    ocena=kile*(stNogic**5-8*stNogic**3+10*stNogic+6)
    dekleta.append((Dekle(stNogic,kile,ocena)))

    
#for i in range(len(dekleta)):
#               print dekleta[i].visina, dekleta[i].starost,dekleta[i].vrednostvis,dekleta[i].vrednoststar


###kolko je odmik od idealnega

def vrednotenje(kaj):
    #enacba: y=math.pi*stNogic**2*kile/6.0
    povprOcena=0.0
    for i in range(len(kaj)):
        povprOcena=povprOcena+kaj[i].ocena
    povprOcena=povprOcena/(len(kaj)*1.0)
    return povprOcena

povprOcena=vrednotenje(dekleta) #tu shrani ono, kar returna, isto ime pac

print ("Povprecna ocena: ",povprOcena)

###devanje dobrih v svojo skupino za seksat

def delitev(gen):
    dobraDekleta=[]

    for i in range(len(gen)):
        if gen[i].ocena>povprOcena:
            dobraDekleta.append(gen[i])

    for i in range(10): #doda 5 random deklet, kar so kao mutacije v populaciji
        stNogic=random.randint(-2500,2200)
        kile=random.randint(1000,10000)
        stNogic=stNogic/1000.000
        kile=kile/1000.000
        ocena=kile*(stNogic**5-8*stNogic**3+10*stNogic+6)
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
        ocena=kile*(stNogic**5-8*stNogic**3+10*stNogic+6)
        novaDekleta.append((Dekle(stNogic,kile, ocena)))
    return novaDekleta

gen=1
while gen < 1000:
###novo seksanje in vrednotenje
    gen=gen+1
    novaDekleta=seksanje(dobraDekleta)
    povprOcena=vrednotenje(novaDekleta)
    if gen%10==0:
        print ("Povprecna ocena: ", povprOcena, "gen: ", gen)
        print (dobraDekleta[1].stNogic, dobraDekleta[1].kile, dobraDekleta[1].ocena)

###nova delitev populacije
    dobraDekleta=delitev(novaDekleta)

alfa=max(novaDekleta, key=lambda d: d.ocena)
print (alfa.stNogic, alfa.kile, alfa.ocena)
