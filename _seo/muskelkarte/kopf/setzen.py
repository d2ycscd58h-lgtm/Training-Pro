"""Kopf aus den Gesichts-Scans (ICT-FaceKit) auf den Körper setzen"""
import sys;sys.path.insert(0,'/home/claude/work/kopf2')
from gesicht import *
from ziele import netz_,LM,F as FI,MAT
from render import M
from koerper import form,haut,sm
from scipy.interpolate import CubicSpline
HALT={'m':(6,-1.5),'f':(-7,3.),'d':(7,-2.5)}
def dreh(g,v,yc=None):
    """Kopfhaltung: Drehung um die Hochachse und Neigung, über den Hals auslaufend"""
    v=np.asarray(v,float);yc=_K[g]['yc'] if yc is None else yc;w=sm((v[...,2]-1402)/75)*(np.abs(v[...,0])<130);a=np.radians(HALT[g][0])*w;x,y=v[...,0],v[...,1]-yc
    X=x*np.cos(a)-y*np.sin(a);Y=x*np.sin(a)+y*np.cos(a);b=np.radians(HALT[g][1])*w;h=np.maximum(v[...,2]-1440,0);return np.stack([X*np.cos(b)+h*np.sin(b),Y+yc,v[...,2]-h*(1-np.cos(b))-X*np.sin(b)],-1)
MASS={'m':(.965,1643),'f':(.985,1640),'d':(.975,1641)}
_K={}
LIPPE={}
def b10(v,s): return np.stack([v[:,0],-v[:,2],v[:,1]],1).astype(np.float64)*10*s
def kugel(v):
    A=np.c_[2*v,np.ones(len(v))];q=np.linalg.lstsq(A,(v**2).sum(1),rcond=None)[0];c=q[:3];return c,np.sqrt(q[3]+c@c)
def kopf(g):
    if g in _K: return _K[g]
    s,top=MASS[g];X,_=netz_(g,2.);X=b10(X,s);lm=X[LM].copy();fa=FI[(FI<11248).all(1)];fs=FI[((FI>=13294)&(FI<14062)).all(1)]
    A,fk,_=kompakt(X,fa);A,fk=cc(A,fk);k,f=A,drei(fk);dz=top-k[:,2].max();k[:,2]+=dz;lm[:,2]+=dz;X[:,2]+=dz
    i,bv,bf=next((m[1],m[2],m[4]) for m in M if m[0]=='_haut');bv=form(g,haut(bv,i)).astype(np.float64)
    ring=lambda v,z,b=6:v[(np.abs(v[:,2]-z)<b)&(np.abs(v[:,0])<95)]
    rb=ring(bv,1392);rk=ring(k,1404);dy=(rb[:,1].min()+rb[:,1].max())/2-(rk[:,1].min()+rk[:,1].max())/2;k[:,1]+=dy;lm[:,1]+=dy;X[:,1]+=dy
    au=[]
    for q in('Left','Right'):
        v,f_,_=kompakt(X,FI[MAT=='M_Sclera'+q]);v,f_=cc(v,f_);c,r=kugel(v);au.append((v,drei(f_),c,r))
    sv,sf,_=kompakt(X,fs)   # Augenhöhlen
    # Lippen: weicher Abstand zur Kontur aus den Landmarken
    P_=lm[48:60][:,[0,2]];t_=np.linspace(0,1,13);cs=CubicSpline(t_,np.r_[P_,P_[:1]],bc_type='periodic')(np.linspace(0,1,160)).astype(np.float32);vo=k[:,1]<np.median(k[:,1])-25
    w=np.zeros(len(k));n_=np.where(vo&(np.abs(k[:,0])<40)&(np.abs(k[:,2]-P_[:,1].mean())<25))[0];w[n_]=[np.clip(cv2.pointPolygonTest(cs[:,None],(float(k[a,0]),float(k[a,2])),True)/1.6+.35,0,1) for a in n_];LIPPE[g]=w
    # Hals: beide Körper überlappen, Halsweite angeglichen
    yc=(rb[:,1].min()+rb[:,1].max())/2;br=lambda v,z:np.percentile(np.abs(ring(v,z,4)[:,0]),92)
    z=k[:,2];w=1-sm((z-1406)/30);fk_=np.clip(br(bv,1424)/br(k,1424),.85,1.18);tv=-(k[:,1]-yc);w=w*(1-sm((tv-12)/26)*sm((z-1396)/14));k[:,0]*=1+w*(fk_-1);k[:,1]=yc+(k[:,1]-yc)*(1+w*(fk_-1))
    k[:,0]*=1-{'m':.085,'f':.05,'d':.06}[g]*(1-sm((z-1432)/44))*sm((np.abs(k[:,0])-22)/26)   # Halsansatz ohne Stufe
    kf=f[(k[f][:,:,2].min(1)>1376)&(np.abs(k[f][:,:,0]).max(1)<np.where(k[f][:,:,2].min(1)<1425,br(bv,1424)+6,999))]
    gr=np.interp(bv[:,1],[yc-78,yc-56,yc-28,yc+45],[1411,1424,1448,1450]);bf2=bf[(bv[bf][:,:,2]<gr[bf]).all(1)]
    v=np.concatenate([bv,k,sv]);Fg=np.concatenate([bf2,kf+len(bv),drei(sf)+len(bv)+len(k)]).astype(np.int32)
    print(g,'Halsbreite Körper/Kopf',br(bv,1424).round(1),br(k,1424).round(1))
    _K[g]=dict(haut=(v.astype(np.float32),Fg),kopf=(k,kf,normalen(k,kf)),augen=[a[:2] for a in au],kug=[a[2:] for a in au],lm=lm,yc=yc,nk=len(bv),top=top);return _K[g]
def naht_glatt(N,I,S,zz):
    """Normalen im Halsband weich überblenden"""
    m=(I>0).astype(np.float32);g=lambda a,s:cv2.GaussianBlur(a,(0,0),s);w=np.clip((zz-1380)/14,0,1)*np.clip((1450-zz)/16,0,1)
    gl=g(np.where(I[...,None]>0,N,0).astype(np.float32),5.5*S)/(g(m,5.5*S)[...,None]+1e-3);return N*(1-w[...,None])+gl*w[...,None]
