#genetskiPlotFitting

import random
random.seed()
import math
from matplotlib.pyplot import *

#X:1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16
#Y:5,5,8,4,2,8,56,12,4,5,21,2,4,5,2,5
xx=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]
yy=[5,5,8,4,2,8,56,12,4,5,21,2,4,5,2,5]

plot(xx,yy,"-")
plot(xx,yy,".")
ylabel('Y')
xlabel('X')
show()

import random
random.seed()
import math

#y=ax^z+bx^(z-1)+...
z=7

#idealna vrednost x
idX=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]

#idealna vrednost y
idY=[5,5,8,4,2,8,56,12,4,5,21,2,4,5,2,5]

#meja kdaj je resitev gledana kot close (0.3 od idY recimo)
meja=0.3

#stevilo generacij (ce prej najde idealno resitev, neha)
stGen=1000

###naredi zacetno populacijo
populacija=1500

#naredi enacbe:
class enacba(object):
    def __init__(self,odmik,y,x,a,b,c,d,e,f,g,h): #z je 7 a-h
        self.odmik=odmik
        self.x=x
        self.y=y
        self.a=a
        self.b=b
        self.c=c
        self.d=d
        self.e=e
        self.f=f
        self.g=g
        self.h=h
enacbe=[]

###naredi populacijo enacb
for j in range(populacija):
    x=[] #prvo naredim prazn x in y, da vsako iteracijo naredi na novo tocke
    y=[]
    odmik=[] #odmik
    a=random.randint(-100,100)/100.0
    b=random.randint(-100,100)/100.0
    c=random.randint(-100,100)/100.0
    d=random.randint(-100,100)/100.0
    e=random.randint(-100,100)/100.0
    f=random.randint(-100,100)/100.0
    g=random.randint(-100,100)/100.0
    h=random.randint(-100,100)/100.0
    for i in range(len(idX)):
        x.append(idX[i])
        y.append(a*x[i]**z+b*x[i]**(z-1)+c*x[i]**(z-2)+d*x[i]**(z-3)+e*x[i]**(z-4)+f*x[i]**(z-5)+g*x[i]**(z-6)+h*x[i]**(z-7))
        odmik.append(abs(idY[i]-y[i])*1.0)
    enacbe.append((enacba(odmik,y,x,a,b,c,d,e,f,g,h)))

###iskanje dobrih in devanje v skupino za seksat
def delitev(gen,idY):
    dobreEnacbe=[]

    odmikVseh=0.0
    for i in range(len(gen)):
        for j in range(len(idY)):
            odmikVseh=abs(gen[i].odmik[j])+odmikVseh
    odmikVseh=odmikVseh/(len(gen))*1.0
    for i in range(len(gen)):
        povprecniOdmik=0.0
        for j in range(len(idY)):
            povprecniOdmik=povprecniOdmik+gen[i].odmik[j]
        if povprecniOdmik<=odmikVseh: #obdrzi tiste, ki imajo skupni odmik pod povprecjem
            dobreEnacbe.append(gen[i])
    print ("dobre1: ",len(dobreEnacbe))
    if len(dobreEnacbe)>=populacija: #ce so vse enacbe dobre, polovicko zamenja z random novimi
        del dobreEnacbe[int(len(dobreEnacbe)/2):]
    print("pazdaj:",len(dobreEnacbe))
    #doda zdaven se ene random, da kao mutira populacija
    for j in range(max(0, populacija-len(dobreEnacbe))): #dopolni populacijo
        x=[] #prvo naredim prazn x in y, da vsako iteracijo naredi na novo tocke
        y=[]
        odmik=[] #odmik
        a=random.randint(-100,100)/100.0
        b=random.randint(-100,100)/100.0
        c=random.randint(-100,100)/100.0
        d=random.randint(-100,100)/100.0
        e=random.randint(-100,100)/100.0
        f=random.randint(-100,100)/100.0
        g=random.randint(-100,100)/100.0
        h=random.randint(-100,100)/100.0
        for i in range(len(idY)):
            x.append(idX[i])
            y.append(a*x[i]**z+b*x[i]**(z-1)+c*x[i]**(z-2)+d*x[i]**(z-3)+e*x[i]**(z-4)+f*x[i]**(z-5)+g*x[i]**(z-6)+h*x[i]**(z-7))
            odmik.append(abs(idY[i]-y[i])*1.0)
        dobreEnacbe.append((enacba(odmik,y,x,a,b,c,d,e,f,g,h)))
    print ("dobre: ",len(dobreEnacbe))
    return dobreEnacbe

dobreEnacbe=delitev(enacbe, idY) #obdrzi dobre iz 1. gen za seksat+ene random nove


###seksanje
def seksanje(dE, idY):
    noveEnacbe=[]

    for j in range(int(populacija/2)):
        nx=[]
        ny=[]
        nodmik=[]
        na=random.randint(0,len(dE)-1)
        nb=random.randint(0,len(dE)-1)
        nc=random.randint(0,len(dE)-1)
        nd=random.randint(0,len(dE)-1)
        ne=random.randint(0,len(dE)-1)
        nf=random.randint(0,len(dE)-1)
        ng=random.randint(0,len(dE)-1)
        nh=random.randint(0,len(dE)-1)
        va=dE[na].a
        vb=dE[nb].b
        vc=dE[nc].c
        vd=dE[nd].d
        ve=dE[ne].e
        vf=dE[nf].f
        vg=dE[ng].g
        vh=dE[nh].h
        for i in range(len(idY)):
            nx.append(idX[i])
            ny.append(va*nx[i]**z+vb*nx[i]**(z-1)+vc*nx[i]**(z-2)+vd*nx[i]**(z-3)+ve*nx[i]**(z-4)+vf*nx[i]**(z-5)+vg*nx[i]**(z-6)+vh*nx[i]**(z-7))
            nodmik.append(abs(idY[i]-ny[i]))
        noveEnacbe.append((enacba(nodmik,ny,nx,va,vb,vc,vd,ve,vf,vg,vh)))
    return noveEnacbe
print("dE:",len(dobreEnacbe))
noveEnacbe=seksanje(dobreEnacbe,idY) #poseksa dobre iz 1. gen

#print (len(noveEnacbe))
gen=1
alfa=[float("inf"),[],idX,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0] #rabim za racunanje najboljse (doli)
while gen<stGen:
    #nova delitev
    dobreEnacbe=delitev(noveEnacbe, idY)
    #novo seksanje
    noveEnacbe=seksanje(dobreEnacbe, idY)

    #dobre in nove enacbe
    noveEnacbe=noveEnacbe+dobreEnacbe
    gen=gen+1
    for i in range(len(noveEnacbe)):
        skupniOdmik=sum(noveEnacbe[i].odmik)
        if skupniOdmik<=alfa[0]:
            alfa[0]=skupniOdmik
            alfa[1]=noveEnacbe[i].y
            alfa[2]=noveEnacbe[i].x
            alfa[3]=noveEnacbe[i].a
            alfa[4]=noveEnacbe[i].b
            alfa[5]=noveEnacbe[i].c
            alfa[6]=noveEnacbe[i].d
            alfa[7]=noveEnacbe[i].e
            alfa[8]=noveEnacbe[i].f
            alfa[9]=noveEnacbe[i].g
            alfa[10]=noveEnacbe[i].h
#izpis najboljse
    if gen%10==0:
        print ("gen:", gen,"meja: ", meja,"\n")
        print(" skupni odmik:",alfa[0],"\n","a:",alfa[3],"\n","b:",alfa[4],"\n",
               "c:",alfa[5],"\n","d:",alfa[6],"\n","e:",alfa[7],"\n","f:",alfa[8],"\n","g:",alfa[9],"\n","h:",alfa[10])

print("_ _ _ _ _ _ _ _ _ _ _ _ ")
print("Rešitev:")
print ("gen:", gen,"\n")
print(" skupni odmik:",alfa[0],"\n","a:",alfa[3],"\n","b:",alfa[4],"\n",
       "c:",alfa[5],"\n","d:",alfa[6],"\n","e:",alfa[7],"\n","f:",alfa[8],"\n","g:",alfa[9],"\n","h:",alfa[10])



