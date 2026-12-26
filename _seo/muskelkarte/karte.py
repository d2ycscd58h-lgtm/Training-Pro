import numpy as np,cv2
import render as R
from render import *
NAMES=['']+[m[0] for m in M];IDS=['']+[m[1] for m in M]
S=R.S;zz=(1705-np.arange(H)/S)[:,None]*np.ones((1,W));xx=np.ones((H,1))*(np.arange(W)/S-350)[None]
TR_MID={'FMA33581','FMA33583','FMA33584','FMA33585'}
GRP=[g for g in G if g[0]!='_']+['_serr','_hals','_schien','_sehne','_knie']
gnum={g:i+1 for i,g in enumerate(GRP)}
def gb(a,s): return cv2.GaussianBlur(a,(0,0),s)
def fuell(Z,m,s):   # Tiefe weichzeichnen, nur innerhalb der Figur
    w=gb(m.astype(np.float32),s)+1e-4;return gb(np.where(m,Z,0).astype(np.float32),s)/w
def licht(Z,I,N,kante=.5,ao=1.):
    m=I>0;n=N/(np.linalg.norm(N,axis=2,keepdims=True)+1e-6)
    L1=np.array([-.42,-.55,.72]);L2=np.array([.6,-.1,.6]);L1/=np.linalg.norm(L1);L2/=np.linalg.norm(L2)
    d=np.clip(n@L1,0,1)*.72+np.clip(n@L2,0,1)*.2+.2
    a=np.zeros_like(d)
    for s,k,g in((2.5*S,5,.34),(8*S,16,.34),(22*S,45,.24)): a+=g*np.clip((fuell(Z,m,s)-Z)/k,0,1)
    h=(L1+np.array([0,0,1]));h/=np.linalg.norm(h);sp=np.clip(n@h,0,1)**28*.28
    e=np.zeros_like(d)
    for dy,dx in((0,1),(1,0),(1,1),(1,-1)): 
        J=np.roll(I,(dy,dx),(0,1));e=np.maximum(e,((J!=I)&m&(J>0)).astype(np.float32))
    e=gb(e.astype(np.float32),.9*S)*2.1
    return np.clip(d*(1-ao*np.clip(a,0,.8))*(1-kante*np.clip(e,0,1)),0,1.2),sp
from koerper import xform,haar
def ansicht(view,g='m'):
    xf=xform(g);Zs,Is,Ns=bild(view,['_haut'],xf);hell=np.interp(zz,[700,760,860],[1,1,1])
    naht=np.zeros((H,W))
    if view=='front':   # Schritt neutral: Fläche aus der Umgebung glätten
        mk=((np.abs(xx)<np.interp(zz,[680,700,765,800,850,880],[30,40,44,44,36,20]))&(zz>676)&(zz<885)).astype(np.uint8)
        kl=.25;mm=cv2.resize(mk,None,fx=kl,fy=kl,interpolation=cv2.INTER_NEAREST)
        n8=cv2.resize(np.clip(Ns*127+128,0,255).astype(np.uint8),None,fx=kl,fy=kl,interpolation=cv2.INTER_AREA);n8=cv2.inpaint(n8,mm,5,cv2.INPAINT_TELEA)
        nf=gb((cv2.resize(n8,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)-128)/127,5*S);w=gb(mk.astype(np.float32),2*S)[...,None];Ns=Ns*(1-w)+nf*w
        z0=fuell(Zs,(Is>0)&(mk==0),14*S);Zs=np.where(mk>0,z0,Zs);naht=np.exp(-(xx/2.6)**2)*np.clip((772-zz)/20,0,1)*(zz>560)
    kopf=(zz>1425)[...,None];Ns=np.where(kopf,gb(Ns,.25*S),Ns)
    alle=[t for t in G if t not in('_haut','abs','lowback')];Z,I,N=bild(view,alle,xf)
    def drauf(teile,ok):
        Z2,I2,N2=bild(view,teile,xf);k=(I2>0)&ok(I);Z[k]=Z2[k];I[k]=I2[k];N[k]=N2[k];return k
    num=lambda *q:[i for i,t in enumerate(NAMES) if t in q];oben=np.zeros((H,W),bool)
    if view=='front': oben=drauf(['abs'],lambda I:(np.isin(I,num('obliques','lats','lowback','midback'))|(I==0))&(zz>815))
    else:
        br=np.interp(zz,[870,900,960,1030,1100,1150],[20,46,52,42,24,0])
        oben=drauf(['lowback'],lambda I:(np.isin(I,num('lats'))|((I==0)&(zz<950)))&(np.abs(xx)<br)&(zz>872))
    # Was von der anderen Körperseite durchscheint oder zu tief liegt, wird nicht gezeigt
    fern=('lats','lowback','midback','glutes','hams','rdelt') if view=='front' else ('chest','fdelt','biceps','quads','adductors','_schien','_hals','abs')
    I[(Zs-Z>34)&np.isin(I,num(*fern))&~oben]=0
    I[(Zs-Z>(62 if view=='front' else 75))&~oben]=0
    if view=='front': I[np.isin(I,num('glutes'))]=0
    for _ in range(2):   # tiefe Löcher und Krümel entfernen
        m=I>0;I[((fuell(Z,m,9*S)-Z>13)|(fuell(Z,m,22*S)-Z>30))&~oben&(np.abs(xx)<165)&(zz>500)]=0
    n,lab,st,_=cv2.connectedComponentsWithStats((I>0).astype(np.uint8));klein=st[:,4]<420;klein[0]=False;I[klein[lab]]=0
    # weiche Übergänge zu Kopf, Händen und Füßen
    ax=np.abs(xx);arm=ax>np.where(zz>890,150,200);hg=np.interp(ax,[190,300],[835,880]);A=np.ones((H,W),np.float32)
    A=np.where(arm,np.clip((zz-hg+4)/42,0,1),np.clip((zz-(118 if view=='front' else 108))/45,0,1))
    A*=np.clip(((1424-20*np.clip(1-ax/70,-1,1) if view=='front' else 1486-ax*.12)-zz)/26,0,1)
    I[(Is==0)|(A<=0)]=0
    Zh,Ih,Nh=netz(view,haar(g))
    hm=(Ih>0)&(Zh>=Zs-1)
    vor=Zh if view=='front' else -Zh;hl=np.interp(vor,[-60,-20,40,75,110,140],[1476,1490,1538,1552,1578,1588]);hl=hl+9*np.exp(-((np.abs(xx)-40)/13)**2)*(vor>60)+1.6*np.sin(xx*.9)+1.2*np.sin(xx*2.3);ha=np.clip((zz-hl)/9,0,1)
    ha=np.where(zz>1625,1,ha)*hm
    return dict(Zs=Zs,Is=Is,Ns=Ns,Z=Z,I=I,N=N,A=A.astype(np.float32),Zh=Zh,hm=hm,ha=ha.astype(np.float32),Nh=Nh,naht=naht)
