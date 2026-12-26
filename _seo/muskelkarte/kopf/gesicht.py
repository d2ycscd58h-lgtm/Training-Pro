from kopf import *
import ctypes,cv2
from render import lib,P
from koerper import normalen
def male(T,w,S,W,H,cx,cy,L1=(-.42,-.55,.72)):
    """T: Liste (v[x,y(vorne -),z], f, farbe, art); w Winkel"""
    c,s=np.cos(np.radians(w)),np.sin(np.radians(w));Z=np.full((H,W),-1e9,np.float32);I=np.zeros((H,W),np.int32);N=np.zeros((H,W,3),np.float32)
    for k,(v,f,*_) in enumerate(T):
        n=normalen(v,f);X=v[:,0]*c+v[:,1]*s;Y=-v[:,0]*s+v[:,1]*c
        q=np.ascontiguousarray(np.stack([(X-cx)*S+W/2,(cy-v[:,2])*S+H/2,-Y],1).astype(np.float32));m=np.ascontiguousarray(np.stack([n[:,0]*c+n[:,1]*s,-n[:,2],-(-n[:,0]*s+n[:,1]*c)],1).astype(np.float32));f=np.ascontiguousarray(f.astype(np.int32));lib.ras(P(q),P(m),P(f),ctypes.c_long(len(f)),k+1,W,H,P(Z),P(I),P(N))
    return Z,I,N
LIPPE={}
def teile(g,extra=()):
    v=grund(g)
    for n,w in extra: v=v+ziel(n,w)
    b=np.array(GR['body']);oben=v[:,1].max();h=b[(v[b][:,:,1].min(1)>v[b.ravel()][:,1].max()-4.2)&(np.abs(v[b][:,:,0]).max(1)<2.6)]
    lp=sum(np.linalg.norm(ziel(n),axis=1) for n in('mouth/mouth-upperlip-volume-incr','mouth/mouth-lowerlip-volume-incr'));lp=np.clip(lp/np.percentile(lp[lp>0],70),0,1)
    K,F,u=kompakt(v,h);q=np.repeat(lp[u][:,None],3,1);F0=F
    for _ in range(2): q,_f=cc(q,F);K,F=cc(K,F)
    LIPPE[g]=q[:,0]
    A=[]
    for s in 'lr': e,f,_=kompakt(v,GR[f'helper-{s}-eye']);e,f=cc(e,f);A.append((e,f))
    d=lambda x:np.stack([x[:,0],-x[:,2],x[:,1]],1)*100.   # MakeHuman: y oben, z vorne -> Körper: z oben, vorne -y
    return (d(K),drei(F)),[(d(e),drei(f)) for e,f in A]
def wimpern(g,extra):
    v=grund(g)
    for n,w in extra: v=v+ziel(n,w)
    A=[]
    for s in 'lr':
        for q in '12':
            if q=='1': continue
            e,f,_=kompakt(v,GR[f'helper-{s}-eyelashes-{q}']);A.append((np.stack([e[:,0],-e[:,2],e[:,1]],1)*100.,drei(f)))
    return A
def zaehne(g,extra,oben=(0,0,0),unten=(0,0,0)):
    v=grund(g)
    for n,w in extra: v=v+ziel(n,w)
    A=[]
    for q,o in(('helper-upper-teeth',oben),('helper-lower-teeth',unten)):
        e,f,_=kompakt(v,GR[q]);e,f=cc(e,f);A.append((np.stack([e[:,0],-e[:,2],e[:,1]],1)*100.+np.array(o,float),drei(f)))
    return A
if __name__=='__main__':
    from karte import licht
    import karte;o=[]
    for g in 'mfd':
        (k,f),A=teile(g);top=k[:,2].max()
        for w in(0,35,90):
            Z,I,N=male([(k,f)]+[(a,b) for a,b in A],w,2.,560,760,0,top-150);karte.S=2.;l,sp=licht(Z,(I>0).astype(np.int32),N,0,.8);c=np.where((I>1)[...,None],[235,233,230.],[200,190,182.]);o.append(np.clip(c*l[...,None]+60*sp[...,None],0,255)*(I>0)[...,None]+30*(I==0)[...,None])
    cv2.imwrite('g1.png',np.hstack(o)[...,::-1].astype(np.uint8))
