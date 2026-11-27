import random
random.seed()
import math
import matplotlib.pyplot as plt

#za risanje grafa
xx=[]
yy=[]

#y=ax^z+bx^(z-1)+...
z=7

#idealna vrednost y
idY=2.93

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
for i in range(populacija):
    a=random.randint(-100,100)/100.0
    b=random.randint(-100,100)/100.0
    c=random.randint(-100,100)/100.0
    d=random.randint(-100,100)/100.0
    e=random.randint(-100,100)/100.0
    f=random.randint(-100,100)/100.0
    g=random.randint(-100,100)/100.0
    h=random.randint(-100,100)/100.0
    x=random.randint(-100,100)/100.0
    y=a*x**z+b*x**(z-1)+c*x**(z-2)+d*x**(z-3)+e*x**(z-4)+f*x**(z-5)+g*x**(z-6)+h*x**(z-7)
    odmik=abs(idY-y)
    enacbe.append((enacba(odmik,y,x,a,b,c,d,e,f,g,h)))

###vrednotenje
def vrednotenje(kaj):
    povprY=0.0
    for i in range(len(kaj)):
        povprY=povprY+kaj[i].y
    povprY=povprY/(len(kaj)*1.0)
    return povprY

povprY=vrednotenje(enacbe) #ovrednoti prvo generacijo
#print (povprY)
###iskanje dobrih in devanje v skupino za seksat
def delitev(gen, meja):
    dobreEnacbe=[]
        
    for i in range(len(gen)):
        if gen[i].odmik<=meja*idY: #ce je y manj kot 30% vstran od idealnega Y
            dobreEnacbe.append(gen[i])
    print ("dobre1: ",len(dobreEnacbe))
    if len(dobreEnacbe)>=populacija: #ce so vse enacbe dobre, polovicko zamenja z random novimi
        del dobreEnacbe[int(len(dobreEnacbe)/2):]
    print("pazdaj:",len(dobreEnacbe))
    #doda zdaven se ene random, da kao mutira populacija
    for i in range(max(0, populacija-len(dobreEnacbe))): #dopolni do velikosti populacije
        a=random.randint(-100,100)/100.0
        b=random.randint(-100,100)/100.0
        c=random.randint(-100,100)/100.0
        d=random.randint(-100,100)/100.0
        e=random.randint(-100,100)/100.0
        f=random.randint(-100,100)/100.0
        g=random.randint(-100,100)/100.0
        h=random.randint(-100,100)/100.0
        x=random.randint(-100,100)/100.0
        y=a*x**z+b*x**(z-1)+c*x**(z-2)+d*x**(z-3)+e*x**(z-4)+f*x**(z-5)+g*x**(z-6)+h*x**(z-7)
        odmik=abs(idY-y)
        dobreEnacbe.append((enacba(odmik,y,x,a,b,c,d,e,f,g,h)))
    print ("dobre: ",len(dobreEnacbe))
    return dobreEnacbe

dobreEnacbe=delitev(enacbe, meja) #obdrzi dobre iz 1. gen za seksat+ene random nove


###seksanje
def seksanje(dE):
    noveEnacbe=[]

    for i in range(int(populacija/2)):
        nx=random.randint(0,len(dE)-1)
        na=random.randint(0,len(dE)-1)
        nb=random.randint(0,len(dE)-1)
        nc=random.randint(0,len(dE)-1)
        nd=random.randint(0,len(dE)-1)
        ne=random.randint(0,len(dE)-1)
        nf=random.randint(0,len(dE)-1)
        ng=random.randint(0,len(dE)-1)
        nh=random.randint(0,len(dE)-1)
        vx=dE[nx].x
        va=dE[na].a
        vb=dE[nb].b
        vc=dE[nc].c
        vd=dE[nd].d
        ve=dE[ne].e
        vf=dE[nf].f
        vg=dE[ng].g
        vh=dE[nh].h
        ny=va*vx**z+vb*vx**(z-1)+vc*vx**(z-2)+vd*vx**(z-3)+ve*vx**(z-4)+vf*vx**(z-5)+vg*vx**(z-6)+vh*vx**(z-7)
        nodmik=abs(ny-idY)
        noveEnacbe.append((enacba(nodmik,ny,vx,va,vb,vc,vd,ve,vf,vg,vh)))
    return noveEnacbe

noveEnacbe=seksanje(dobreEnacbe) #poseksa dobre iz 1. gen

#print (len(noveEnacbe))
gen=1
alfa=[idY*100.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0] #rabim za racunanje najboljse (doli)
while gen<stGen:
    #ovrednotenje povprecnY nasledne gen
    povprY=vrednotenje(noveEnacbe)
    #print (povprY)
    #nova delitev
    dobreEnacbe=delitev(noveEnacbe, meja)
##    #novo seksanje
    noveEnacbe=seksanje(dobreEnacbe)

    #dibre in nove enacbe
    noveEnacbe=noveEnacbe+dobreEnacbe
    gen=gen+1
    for i in range(len(noveEnacbe)):
            if noveEnacbe[i].odmik<=alfa[0]:
                alfa[0]=noveEnacbe[i].odmik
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
    xx.append(gen)
    yy.append(alfa[0])
#izpis najboljse
    if gen%10==0:
        for i in range(len(noveEnacbe)):
            if noveEnacbe[i].odmik<=alfa[0]:
                alfa[0]=noveEnacbe[i].odmik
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
    #print(len(alfa))
        print ("gen:", gen,"meja: ", meja,"\n")
        print(" odmik:",alfa[0]/idY*100.0,"%\n","y:",alfa[1],"\n","x:",alfa[2],"\n","a:",alfa[3],"\n","b:",alfa[4],"\n",
               "c:",alfa[5],"\n","d:",alfa[6],"\n","e:",alfa[7],"\n","f:",alfa[8],"\n","g:",alfa[9],"\n","h:",alfa[10],"\n")
    if alfa[0]/idY*100.0<=0.001:
        break

print("_ _ _ _ _ _ _ _ _ _ _ _ ")
print("Rešitev:")
print ("gen:", gen,"\n")
print(" odmik:",alfa[0]/idY*100.0,"%\n","y:",alfa[1],"\n","x:",alfa[2],"\n","a:",alfa[3],"\n","b:",alfa[4],"\n",
       "c:",alfa[5],"\n","d:",alfa[6],"\n","e:",alfa[7],"\n","f:",alfa[8],"\n","g:",alfa[9],"\n","h:",alfa[10],"\n")



plt.plot(xx,yy,"-")
plt.ylabel('odmik')
plt.xlabel('generacija')
plt.show()
