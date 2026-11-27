import random
random.seed()

###kaka je idealna
idVis=164
idStar=18


###naredi zacetno populacijo
populacija=1000

class Dekle(object):
    def __init__(self, visina, starost,vrednostvis, vrednoststar):
        self.visina=visina
        self.starost=starost
        self.vrednostvis=vrednostvis
        self.vrednoststar=vrednoststar
        
dekleta=[]


for i in range(populacija): #naredi populacijo deklet pa jim da visino in starost
    vis=random.randint(10,195)
    star=random.randint(1,70)
    ocenavis=idVis-vis
    ocenastar=idStar-star
    dekleta.append((Dekle(vis,star,ocenavis,ocenastar)))

    
#for i in range(len(dekleta)):
#               print dekleta[i].visina, dekleta[i].starost,dekleta[i].vrednostvis,dekleta[i].vrednoststar


###kolko je odmik od idealnega

def napaka(kaj):
    povprVisError=0
    povprStarError=0
    for i in range(len(kaj)):
        povprVisError=povprVisError+abs(kaj[i].vrednostvis)/(len(kaj)*1.0)
        povprStarError=povprStarError+abs(kaj[i].vrednoststar)/(len(kaj)*1.0)
    return povprVisError, povprStarError

(povprVisError,povprStarError)=napaka(dekleta) #tu shrani ono, kar returna, isto ime pac

print ("visinski error in starostni error: ",povprVisError, povprStarError)

###devanje dobrih v svojo skupino za seksat

def delitev(gen):
    dobroVelikaDekleta=[]
    dobroStaraDekleta=[]
    dobraDekleta=[]

    for i in range(len(gen)):
        if abs(gen[i].vrednostvis)<=abs(povprVisError):
            dobroVelikaDekleta.append(gen[i])

    for i in range(len(gen)):
        if abs(gen[i].vrednoststar)<=abs(povprStarError):
            dobroStaraDekleta.append(gen[i])


        
    dobraDekleta=dobroVelikaDekleta+dobroStaraDekleta
    for i in range(5):
        vis=random.randint(10,195)
        star=random.randint(1,100)
        ocenavis=idVis-vis
        ocenastar=idStar-star
        dobraDekleta.append((Dekle(vis,star,ocenavis,ocenastar)))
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
        novaDekleta.append((Dekle(dobraDekleta[naklucna1].visina,dobraDekleta[naklucna2].starost,dobraDekleta[naklucna1].vrednostvis,dobraDekleta[naklucna2].vrednoststar)))
    return novaDekleta

gen=1
while abs(povprVisError)>0.1 or abs(povprStarError) >0.1:
###nova napaka
    gen=gen+1
    novaDekleta=seksanje(dobraDekleta)
    (povprVisError,povprStarError)=napaka(novaDekleta)
    print (idVis-povprVisError, idStar-povprStarError, "gen: ", gen)

###nova delitev populacije
    dobraDekleta=delitev(novaDekleta)

print (dobraDekleta[0].visina, dobraDekleta[0].starost,dobraDekleta[0].vrednostvis,dobraDekleta[0].vrednoststar)



