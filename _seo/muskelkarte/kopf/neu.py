"""Ganze Figur: Körper + Muskeln (karte.py) mit neuem Kopf, Haut und Haaren.  neu.schichten(g,ansicht)"""
from haare import *
import karte,probe
from karte import licht,gb,NAMES,IDS,TR_MID
from probe import farbe,CA
S,W,H=karte.S,karte.W,karte.H
HAUT=(216,168,138);LEER=(150,147,143)
import inspect
_o=karte.bild
def fig(g,view):
    K=kopf(g);K.setdefault('sch',Schaedel(K['kopf'][0],K['top']));T=[(dreh(g,a).astype(np.float32),b) for a,b in [K['haut']]+K['augen']];w=0 if view=='front' else 180;cz=1705-H/2/S;return male(T,w,S,W,H,0,cz),w,cz
def ansicht(view,g):
    (Z,I,N),w,cz=fig(g,view);K=kopf(g)
    # feine Lücke zwischen den Lippen schließen
    zo=(karte.zz>1440)&(karte.zz<1500)&(np.abs(karte.xx)<40) if view=='front' else np.zeros((H,W),bool);Zc=cv2.morphologyEx(np.where(I>0,Z,-1e3).astype(np.float32),cv2.MORPH_CLOSE,np.ones((int(3.5*S)|1,)*2,np.uint8));lk=zo&(Zc-np.where(I>0,Z,-1e3)>14);mI=((I>0)&~lk).astype(np.uint8)
    if lk.any(): Z=np.where(lk,Zc-1.,Z).astype(np.float32);I=np.where(lk,1,I).astype(np.int32);N=np.where(lk[...,None],gb(N*mI[...,None],1.5*S)/(gb(mI.astype(np.float32),1.5*S)[...,None]+1e-3),N).astype(np.float32)
    B_=haut_farbe(g,K,w,S,W,H,0,cz,Z,I,HAUT);lw=np.clip(gb(lk.astype(np.float32),.35*S)*1.5,0,1)[...,None];B_=B_*(1-lw)+np.array([112,62,56.])*lw
    if view=='front':   # Nasenlöcher: Öffnung glätten, nur ein kleiner Schatten bleibt
        lo_=np.clip(gb(K['loch'].astype(np.float32),.7*S)*1.9,0,1);m1=(I==1);mf_=m1.astype(np.float32);gN=gb(N*mf_[...,None],2.6*S)/(gb(mf_,2.6*S)[...,None]+1e-3);N=np.where(m1[...,None],N*(1-lo_[...,None])+gN*lo_[...,None],N).astype(np.float32);Z=np.where(m1,Z*(1-lo_)+karte.fuell(Z,m1,2.6*S)*lo_,Z).astype(np.float32)
    gm=np.clip(gb(K['gm'].astype(np.float32),.6*S)*1.3,0,1)[...,None] if view=='front' else np.zeros((H,W,1));N=N*gm+naht_glatt(N,I,S,karte.zz)*(1-gm)
    karte.bild=lambda v,t,xf=None:(Z.copy(),I.copy(),N.copy()) if t==['_haut'] else _o(v,t,xf)
    karte.haar=lambda g:[(np.zeros((3,3),np.float32)-9e3,np.zeros((3,3),np.float32),np.array([[0,1,2]],np.int32))]
    a=karte.ansicht(view,g);K=kopf(g);kn=a['Zs'][int((1705-1462)*S),W//2] if view=='front' else 1e9
    m=(a['Is']>0)&(karte.zz>1330)&(karte.zz<(1470 if view=='front' else 1500))&(a['Zs']<kn-14)&(gm[...,0]<.25);w_=gb((m&(karte.zz>1372)&(karte.zz<1462)).astype(np.float32),3*S)[...,None]*m[...,None];mf=gb(m.astype(np.float32),6*S)+1e-3
    a['Zs']=a['Zs']*(1-w_[...,0])+gb(np.where(m,a['Zs'],0).astype(np.float32),6*S)/mf*w_[...,0];a['Ns']=a['Ns']*(1-w_)+gb(np.where(m[...,None],a['Ns'],0).astype(np.float32),6*S)/mf[...,None]*w_
    a['B']=B_;a['Iz']=I;a['gm']=K['gm'] if view=='front' else None;a['fein']=K['fein'];a['lip']=K['lip'];a['loch']=K['loch'];a['schl']=K['schl'];a['zug']=K['zug']
    a['hm'],a['hc'],zh=frisur(g,K,w,S,W,H,0,cz,np.where(a['Is']>0,a['Zs'],-1e9))
    vor=(a['hm']&(zh>a['Zs']+2.5)).astype(np.float32);sc=lambda dx,dy,b:gb(cv2.warpAffine(vor,np.float32([[1,0,dx*S],[0,1,dy*S]]),(W,H)),b*S);a['hs']=np.clip(.55*sc(2,4,1.6)+.45*sc(5,11,5),0,1)*(karte.zz>1380);return a
def malen(a,F,bg=(27,27,25),glas=0.,roh=False):
    fi=(a['Is']>0)|a['hm'];I=a['I'];g_={'m':0}
    ls,ss=licht(a['Zs'],a['Is'],a['Ns'],0,.8);ls=ls*(1-.6*a['naht']);lm,sm_=licht(a['Z'],I,a['N']);ls=ls*(1-.42*a['hs']);ges=(gb(a['gm'].astype(np.float32),2*S) if a['gm'] is not None else 0*karte.zz)*np.isin(a['Iz'],(1,2,3))
    if ges.max()>0:
        mm=((a['Is']>0)&(a['Iz']==1)).astype(np.float32);ngl=lambda q:gb(a['Ns']*mm[...,None],q*S)/(gb(mm,q*S)[...,None]+1e-3);fe=gb(a['fein'].astype(np.float32),1.5*S)[...,None];Nw=ngl(.45);lo_=np.clip(gb(a['loch'].astype(np.float32),.8*S)*1.4,0,1)[...,None];Nw=Nw*(1-lo_)+ngl(3.4)*lo_;Nw=np.where((a['Iz']>1)[...,None],a['Ns'],Nw);Nw=Nw/(np.linalg.norm(Nw,axis=2,keepdims=True)+1e-6);l0=licht(a['Zs'],a['Is'],Nw,0,.8)[0];we=np.clip(.62+.40*Nw[...,2]+.14*(-Nw[...,0]*.6-Nw[...,1]*.7),0,1.15);lf=(.80*l0+.27*we)*(1-.26*a['hs']);lo=gb(a['loch'].astype(np.float32),.6*S);gl_=gb(lf.astype(np.float32),3.*S);lf=lf+(np.clip(lf,gl_*.90,gl_*1.0)-lf)*np.clip(lo*1.6,0,1);lf=lf*(1-.50*a['schl']);lf=np.where(a['Iz']>1,.45*l0+.52,lf);de=np.clip(ls/(gb(ls.astype(np.float32),3.2*S)+1e-3),.80,1.03);lf=lf*(1+(de-1)*1.0*gb(a['lip'].astype(np.float32),S));ls=ls*(1-ges)+lf*ges;ss=ss*(1-ges*np.where(a['Iz']>1,.2,.35))
    l3=np.clip(ls,0,1.2)[...,None]**np.array([.80,1.0,1.08]);im=a['B']*l3+255*ss[...,None]*(.10+.35*np.isin(a['Iz'],(2,3))[...,None])
    im=np.where(((a['Iz']>3)&(a['Iz']<6))[...,None],im*.25+np.array([38,30,27.])*.75,im);
    if glas:
        nz=np.clip(a['Ns'][...,2]/(np.linalg.norm(a['Ns'],axis=2)+1e-6),0,1);ge=sm((karte.zz-1352)/100)   # Haut wird vom Schlüsselbein bis zum Kinn gleichmäßig deckender
        if a['gm'] is not None: ge=np.maximum(ge,gb(a['gm'].astype(np.float32),5*S)*np.clip((karte.zz-1420)/25,0,1))
        mk=np.isin(a['Iz'],(2,3,4,5,6,7));fr=(1-nz)**2.2
        al=.17+.34*fr;al=al+(.70-al)*ge;al=al+(.95-al)*a['zug']*(a['gm'] is not None);al=np.where(mk,.92,al);al=gb(al.astype(np.float32),.6)[...,None];gr=im.mean(2,keepdims=True)
        q_=(.35*(1-ge))[...,None];im=(im*(1-q_)+gr*q_)*1.14;im=im*al+np.array(bg)*(1-al)+(np.array([150,185,205.])*np.clip(fr*np.clip(ls+.25,.35,1),0,1)[...,None]*.62*(1-.55*ge)[...,None]+255*ss[...,None]*.26*(1-.6*ge)[...,None])*(~mk)[...,None]
    if roh: return im,al[...,0],lm,sm_
    c=np.zeros((len(NAMES),3))
    for i,g in enumerate(NAMES):
        if i==0: continue
        if IDS[i] in TR_MID: g='midback'
        c[i]=farbe(F[g],CA) if F.get(g) else np.array(LEER)*(1.2 if g in('_sehne','_knie') else 1)
    mu=c[I]*(.12+1.02*lm[...,None])+255*sm_[...,None]*.7;k=(gb((I>0).astype(np.float32),.7)*a['A'])[...,None];im=im*(1-k)+np.where((I>0)[...,None],mu,im)*k
    h=gb(a['hm'].astype(np.float32),.6)[...,None];im=im*(1-h)+np.where(a['hm'][...,None],a['hc'],im)*h;f=gb(fi.astype(np.float32),.6)[...,None];return np.clip(im*f+np.array(bg)*(1-f),0,255)
if __name__=='__main__':
    o=[]
    for g in 'mfd':
        for v in('front','back'): a=ansicht(v,g);np.savez_compressed(f'/tmp/neu_{g}_{v}.npz',**a);o.append(malen(a,probe.F))
    np.save('/tmp/neu.npy',np.stack(o).astype(np.uint8));cv2.imwrite('n1.png',cv2.resize(np.hstack(o)[...,::-1].astype(np.uint8),None,fx=.38,fy=.38,interpolation=cv2.INTER_AREA));cv2.imwrite('n2.png',cv2.resize(np.hstack([x[:int(620*S/1.0*.72),180:-180] for x in o])[...,::-1].astype(np.uint8),None,fx=.55,fy=.55,interpolation=cv2.INTER_AREA))
