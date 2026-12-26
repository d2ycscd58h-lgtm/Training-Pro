"""Muskelkarte der App: img/koerper/<k>-<ansicht>-4.webp (durchscheinende Haut, neutraler Kopf, Licht, Fasern) und die Flächen als Pfade.
Aufruf je Körper (spart Speicher): MKS=2 python3 export.py <m|f|d> aus/ 540 66"""
from kantig import *
import json
from PIL import Image
g=sys.argv[1];Z_=sys.argv[2];BR=int(sys.argv[3]);Q=int(sys.argv[4]);os_=__import__('os');os_.makedirs(Z_,exist_ok=True)
X0,Y0,X1,Y1=int(12*S),int(5*S),int(688*S),int(1735*S)
def grp(i): return 'midback' if IDS[i] in TR_MID else NAMES[i]
def pfad(m,eps,mind=90):
    m=m[Y0:Y1,X0:X1].astype(np.uint8);c,h=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);d=''
    for q in c:
        if cv2.contourArea(q)<mind*S*S/1.6: continue
        a=np.round(cv2.approxPolyDP(q,eps*S,True)[:,0]/S).astype(int);a=a[np.r_[True,np.any(np.diff(a,axis=0),1)]]
        if len(a)<3: continue
        r=np.diff(a,axis=0);d+=f'M{a[0][0]} {a[0][1]}l'+' '.join(f'{x}{"" if y<0 else " "}{y}' for x,y in r).replace(' -','-')+'z'
    return d
R={}
for v in('front','back'):
    a=ansichtK(v,g);I=a['I'];m=I>0;hm=np.zeros((H,W),bool);a['hc']=np.zeros((H,W,3));fig_=(a['Is']>0)|hm
    Ps,As,lm,sm_=malenN(a,{},'glas',bg=(0,0,0),roh=True);Ps=np.clip(Ps,0,255)
    # Muskel: Farbe*(1-A)+P, die Farbe kommt in der App aus den Flächen darunter
    s=.12+1.02*lm;hl=np.clip(sm_*.7+np.maximum(0,s-1)*.5,0,1);Am=1-np.clip(s,0,1)*(1-hl);Pm=255*hl[...,None]
    k=gb(m.astype(np.float32),.7)*a['A'];A=As*(1-k)+Am*k;P=Ps*(1-k[...,None])+Pm*k[...,None]
    h=gb(hm.astype(np.float32),.6);A=A*(1-h)+h;P=P*(1-h[...,None])+np.where(hm[...,None],a['hc'],P)*h[...,None]
    A=np.maximum(A,np.clip(P.max(2)/255,0,1));f=gb(fig_.astype(np.float32),.6);A=A*f;P=P*f[...,None]
    r=np.dstack([P,A*255])[Y0:Y1,X0:X1].astype(np.float32);r=cv2.resize(r,(BR,round(BR*(Y1-Y0)/(X1-X0))),interpolation=cv2.INTER_AREA);al=r[...,3:]/255
    rgb=np.where(al>.004,r[...,:3]/np.maximum(al,.004),0);Image.fromarray(np.dstack([np.clip(rgb,0,255),np.clip(r[...,3],0,255)]).round().astype(np.uint8),'RGBA').save(f'{Z_}{g}-{v}-4.webp',quality=Q,alpha_quality=73,method=6)
    voll=cv2.erode(fig_.astype(np.uint8),np.ones((3,3),np.uint8),iterations=2)>0;T={'_sil':pfad(a['Is']>0,.7),'_b':pfad(m&voll,.9,25)};N_=np.array(['']+[grp(i) for i in range(1,len(NAMES))])[I]
    for t in sorted(set(N_.ravel())-{''}):
        if t in('_serr','_hals','_schien'): continue
        d=pfad(cv2.dilate((N_==t).astype(np.uint8),np.ones((3,3),np.uint8))&voll&m,.9)
        if d: q='_s' if t in('_sehne','_knie') else t;T[q]=T.get(q,'')+d
    R[v]=T;print(g,v,os_.path.getsize(f'{Z_}{g}-{v}-4.webp'),len(json.dumps(T)))
json.dump(R,open(f'{Z_}flaechen-{g}.json','w'),separators=(',',':'))
