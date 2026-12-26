from karte import *
import sys
def hexc(h): return np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
def farbe(v,st):
    x=[a for a,_ in st];c=np.array([hexc(b)/255 for _,b in st])**2.2
    return (np.array([np.interp(v,x,c[:,k]) for k in range(3)])**(1/2.2))*255
F={'chest':12,'fdelt':9,'sdelt':5,'rdelt':4,'triceps':8,'biceps':6,'abs':3,'lats':11,'midback':7,'traps':3,'quads':6,'hams':4,'glutes':5,'calves':2,'forearms':1.5,'lowback':2}
BG=np.array([27,27,25.])
def male(a,st,F=F,bg=BG,haut=(116,113,110),leer=(142,138,134)):
    kopf=a['Is']>0;I=a['I']
    ls,ss=licht(a['Zs'],a['Is'],a['Ns'],0,.8);lm,sm=licht(a['Z'],I,a['N'])
    ls=ls*(1-.6*a['naht']);im=np.array(haut)*ls[...,None]+255*ss[...,None]*.25
    c=np.zeros((len(NAMES),3))
    for i,g in enumerate(NAMES):
        if i==0: continue
        if IDS[i] in TR_MID: g='midback'
        c[i]=farbe(F[g],st) if F.get(g) else (np.array(leer)*1.22 if g in('_sehne','_knie') else leer)
    m=I>0;mu=c[I]*(.12+1.02*lm[...,None])+255*sm[...,None]*.7
    k=(gb(m.astype(np.float32),.7)*a['A'])[...,None];im=im*(1-k)+np.where(m[...,None],mu,im)*k
    hm=a['hm'];lh,sh=licht(np.where(hm,a['Zh'],-1e9),hm.astype(np.int32),a['Nh'],0,.7);hk=gb(a['ha'],.8)[...,None]
    im=im*(1-hk)+np.where(hm[...,None],np.array([66,60,56.])*(.25+lh[...,None])+255*sh[...,None]*.35,im)*hk
    fig=(gb((kopf|hm).astype(np.float32),.6)[...,None]);im=im*fig+np.array(bg)*(1-fig)
    return np.clip(im,0,255)[...,::-1]
CA=[(0,'#a9d8ff'),(3,'#4fb3f0'),(6,'#1fbfb0'),(10,'#2fd35f')];CB=[(0,'#ffe3a1'),(3,'#ffb648'),(6,'#ff7a35'),(10,'#e5283a')]
if __name__=='__main__':
    o=np.hstack([male(ansicht(v,g),CA) for g in 'mf' for v in('front','back')])
    cv2.imwrite('r3.png',cv2.resize(o.astype(np.uint8),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
