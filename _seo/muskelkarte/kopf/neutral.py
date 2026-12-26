"""Neutraler Kopf: glatte Form ohne Gesicht, Ohren, Haare. Nur die Größe unterscheidet Mann, Frau, Divers."""
import neu
from neu import *
_o=neu._o
EI={'m':(73,1643,1431),'f':(66.5,1640,1443),'d':(69.5,1641,1437)}   # halbe Breite, Scheitel, Kinn
def ei(g,yc,yh):
    B,t,k=EI[g];zc=k+(t-k)*.60;ph=np.linspace(-np.pi/2,np.pi/2,120);th=np.linspace(0,2*np.pi,160,endpoint=False);c,s=np.cos(ph),np.sin(ph);u=np.clip(-s,0,1);e=np.where(s>0,1.,.80);e2=np.where(s>0,1.,.84)
    z=zc+np.where(s>0,(t-zc)*s,(zc-k)*s);w=B*c**e*(1-.17*u**2);dv=B*1.20*c**e2*(1-.06*u**2);dh=B*1.30*c**np.where(s>0,1.,.95)*(1-.40*u**2);my=yh-12*u**2
    x=w[:,None]*np.sin(th);cy=np.cos(th);y=my[:,None]-np.where(cy>0,dv[:,None]*cy,dh[:,None]*cy);v=np.stack([x,y,z[:,None]*np.ones_like(th)],-1).reshape(-1,3)
    n,m=len(ph),len(th);i=np.arange(n-1)[:,None]*m+np.arange(m)[None];j=np.arange(n-1)[:,None]*m+(np.arange(m)[None]+1)%m
    return v.astype(np.float32),np.concatenate([np.stack([i,j,j+m],-1).reshape(-1,3),np.stack([i,j+m,i+m],-1).reshape(-1,3)]).astype(np.int32)
def netzN(g):
    K=kopf(g);v,f=K['haut'];nk=K['nk'];k=K['kopf'][0];yc=K['yc'];q=k[k[:,2]>1540][:,1];yh=(np.percentile(q,1)+q.max())/2+2;bv=v[:nk];body=f[(f<nk).all(1)]
    # Hals: glatte Röhre, beginnt mit dem Querschnitt des Körpers und führt leicht nach vorn in den Kopf
    r=bv[(np.abs(bv[:,2]-1407)<5)&(np.abs(bv[:,0])<30)];y0,y1=r[:,1].min(),r[:,1].max();hb={'m':56.,'f':48.5,'d':53.}[g];Z_=np.linspace(1380,1512,60);th=np.linspace(0,2*np.pi,120,endpoint=False);t=sm((Z_-1405)/95)
    my=(y0+y1)/2+(yh+6-(y0+y1)/2)*t*.75;d=(y1-y0)/2*(1-.02*t)*np.interp(Z_,[1380,1412],[.90,1.]);w=hb*np.interp(Z_,[1380,1408,1425,1450,1512],[.90,.985,1.,.985,1.0])
    V=np.stack([w[:,None]*np.sin(th),my[:,None]-d[:,None]*np.cos(th),Z_[:,None]*np.ones_like(th)],-1).reshape(-1,3);n,m=60,120;i=np.arange(n-1)[:,None]*m+np.arange(m)[None];j=np.arange(n-1)[:,None]*m+(np.arange(m)[None]+1)%m;nf=np.concatenate([np.stack([i,j,j+m],-1).reshape(-1,3),np.stack([i,j+m,i+m],-1).reshape(-1,3)])
    e,ef=ei(g,yc,yh);print(g,'Hals',y0.round(),y1.round(),'Kopfmitte',round(float(yh)));return [(np.concatenate([bv,V]).astype(np.float32),np.concatenate([body,nf+nk]).astype(np.int32)),(e,ef)]
def ansichtN(view,g):
    cz=1705-H/2/S;T=netzN(g);Z,I,N=male(T,0 if view=='front' else 180,S,W,H,0,cz);kp=(I==2).astype(np.float32);I=(I>0).astype(np.int32);N=naht_glatt(N,I,S,karte.zz).astype(np.float32)
    if view=='back': m_=(I>0).astype(np.float32);w=(np.exp(-((karte.zz-(1480 if g=='m' else 1494))/24)**2))[...,None];N=(N*(1-w)+gb(N*m_[...,None],9*S)/(gb(m_,9*S)[...,None]+1e-3)*w).astype(np.float32);Z=(Z*(1-w[...,0])+karte.fuell(Z,I>0,6*S)*w[...,0]).astype(np.float32)
    karte.bild=lambda v,t,xf=None:(Z.copy(),I.copy(),N.copy()) if t==['_haut'] else _o(v,t,xf);karte.haar=lambda g:[(np.zeros((3,3),np.float32)-9e3,np.zeros((3,3),np.float32),np.array([[0,1,2]],np.int32))]
    a=karte.ansicht(view,g);a['kp']=kp;v=cv2.warpAffine(kp,np.float32([[1,0,1.5*S],[0,1,13*S]]),(W,H));a['sch']=np.clip(gb(v,6*S)*1.25,0,1)*(1-gb(kp,.5*S)) if view=='front' else kp*0;return a
def malenN(a,F,art,bg=(27,27,25),roh=False):
    """art 'glas': wie der Körper, nur Umriss · 'matt': über den Hals zu einem ruhigen, matten Grau"""
    fi=a['Is']>0;I=a['I'];ls,ss=licht(a['Zs'],a['Is'],a['Ns'],0,.8);ls=ls*(1-.6*a['naht'])*(1-.50*a['sch']);lm,sm_=licht(a['Z'],I,a['N'])
    nz=np.clip(a['Ns'][...,2]/(np.linalg.norm(a['Ns'],axis=2)+1e-6),0,1);fr=(1-nz)**2.2;kz=sm((karte.zz-1352)/100)
    B=np.ones((H,W,3))*np.array([196,176,163.]);im=B*np.clip(ls,0,1.2)[...,None]*1.1
    if art=='glas': al=.17+.34*fr;al=al+kz*(.05+.22*fr);rim=.62+.34*kz;gl=.26+.22*kz
    else:
        G_=np.array([150,154,160.])*np.clip(ls*1.06+.04,0,1.2)[...,None];im=im*(1-kz[...,None])+G_*kz[...,None];al=.17+.34*fr;al=al+(.93-al)*kz;rim=.62*(1-.45*kz);gl=.26+.10*kz
    al=al[...,None];im=im*al+np.array(bg)*(1-al)+np.array([150,185,205.])*(np.clip(fr*np.clip(ls+.25,.35,1),0,1)*rim)[...,None]+255*(ss*gl)[...,None]
    if roh: return im,al[...,0],lm,sm_
    c=np.zeros((len(NAMES),3))
    for i,n in enumerate(NAMES):
        if i==0: continue
        if IDS[i] in TR_MID: n='midback'
        c[i]=farbe(F[n],CA) if F.get(n) else np.array(LEER)*(1.2 if n in('_sehne','_knie') else 1)
    mu=c[I]*(.12+1.02*lm[...,None])+255*sm_[...,None]*.7;k=(gb((I>0).astype(np.float32),.7)*a['A'])[...,None];im=im*(1-k)+np.where((I>0)[...,None],mu,im)*k
    f=gb(fi.astype(np.float32),.6)[...,None];return np.clip(im*f+np.array(bg)*(1-f),0,255)
if __name__=='__main__':
    g=sys.argv[1]
    for v in('front','back'):
        a=ansichtN(v,g)
        for q in('glas','matt'): cv2.imwrite(f'/tmp/nk_{g}_{v}_{q}.png',malenN(a,probe.F,q).astype(np.uint8)[...,::-1])
