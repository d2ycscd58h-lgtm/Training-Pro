"""Erzeugt aus dem 3D-Modell die Muskelkarte der App: img/koerper/<k>-<ansicht>.webp (Licht, Fasern, Haare) und die Flächen als Pfade (flaechen.json)"""
from probe import *
import json,sys
from PIL import Image
Z_=sys.argv[1] if len(sys.argv)>1 else 'aus/';BR=int(sys.argv[2]) if len(sys.argv)>2 else 480;Q=int(sys.argv[3]) if len(sys.argv)>3 else 62
import os;os.makedirs(Z_,exist_ok=True)
X0,Y0,X1,Y1=int(12*S),int(5*S),int(688*S),int(1735*S)
HAUT=np.array([116,113,110.]);HAAR=np.array([66,60,56.]);LEER='#8e8a86'
def grp(i): return 'midback' if IDS[i] in TR_MID else NAMES[i]
def pfad(m,eps):
    m=m[Y0:Y1,X0:X1].astype(np.uint8);c,h=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);d=''
    for q in c:
        if cv2.contourArea(q)<90*S: continue
        a=np.round(cv2.approxPolyDP(q,eps*S,True)[:,0]/S).astype(int);a=a[np.r_[True,np.any(np.diff(a,axis=0),1)]]
        if len(a)<3: continue
        r=np.diff(a,axis=0);d+=f'M{a[0][0]} {a[0][1]}l'+' '.join(f'{x}{"" if y<0 else " "}{y}' for x,y in r).replace(' -','-')+'z'
    return d
P_={}
for g in 'mfd':
    P_[g]={}
    for v in('front','back'):
        a=ansicht(v,g);I=a['I'];m=I>0;kopf=a['Is']>0;hm=a['hm']
        ls,ss=licht(a['Zs'],a['Is'],a['Ns'],0,.8);ls=ls*(1-.6*a['naht']);lm,sm=licht(a['Z'],I,a['N']);lh,sh=licht(np.where(hm,a['Zh'],-1e9),hm.astype(np.int32),a['Nh'],0,.7)
        # Ziel = Farbe*(1-A)+P, A und P werden zum Bild (Farbe kommt in der App aus den Flächen darunter)
        def schicht(s,w): hl=np.clip(w+np.maximum(0,s-1)*.5,0,1);A=1-np.clip(s,0,1)*(1-hl);return A,255*hl
        As,Ps=schicht(ls,ss*.25);Am,Pm=schicht(.12+1.02*lm,sm*.7);Ps=np.repeat(Ps[...,None],3,2);Pm=np.repeat(Pm[...,None],3,2)
        km=gb(m.astype(np.float32),.7)
        # weiche Enden (Hals, Hand, Fuß): dort deckt das Bild die Muskelfarbe mit Haut zu
        f=(1-a['A'])*m;hs=np.clip(HAUT*np.clip(ls,0,1.2)[...,None]+255*ss[...,None]*.25,0,255)
        A=As*(1-km)+Am*km;PP=Ps*(1-km[...,None])+Pm*km[...,None]
        A=A*(1-f)+f;PP=PP*(1-f[...,None])+hs*f[...,None]
        hk=gb(a['ha'],.8);hc=np.clip(HAAR*(.25+lh[...,None])+255*sh[...,None]*.35,0,255);A=A*(1-hk)+hk;PP=PP*(1-hk[...,None])+hc*hk[...,None]
        fig=gb((kopf|hm).astype(np.float32),.6);A*=fig;PP*=fig[...,None]
        r=np.dstack([PP,A*255])[Y0:Y1,X0:X1].astype(np.float32);h=round(BR*(Y1-Y0)/(X1-X0));r=cv2.resize(r,(BR,h),interpolation=cv2.INTER_AREA)
        al=r[...,3:]/255;rgb=np.where(al>.004,r[...,:3]/np.maximum(al,.004),0);Image.fromarray(np.dstack([np.clip(rgb,0,255),np.clip(r[...,3],0,255)]).round().astype(np.uint8),'RGBA').save(f'{Z_}{g}-{v}.webp',quality=Q,alpha_quality=Q+8,method=6)
        voll=cv2.erode((kopf|hm).astype(np.uint8),np.ones((3,3),np.uint8),iterations=2)>0;T={'_sil':pfad(voll,.6)};N_=np.array(['']+[grp(i) for i in range(1,len(NAMES))])[I]
        for t in sorted(set(N_.ravel())-{''}):
            mk=cv2.dilate((N_==t).astype(np.uint8),np.ones((3,3),np.uint8))&voll&((I>0)|(a['A']>=1))
            k='_n' if t in('_serr','_hals','_schien') else '_s' if t in('_sehne','_knie') else t;d=pfad(mk,.9)
            if d: T[k]=T.get(k,'')+d
        P_[g][v]=T
json.dump(P_,open(Z_+'flaechen.json','w'),separators=(',',':'))
for f in sorted(os.listdir(Z_)): print(f,os.path.getsize(Z_+f))
print({g:len(json.dumps(P_[g])) for g in P_},{t:len(d) for t,d in P_['m']['front'].items()})
