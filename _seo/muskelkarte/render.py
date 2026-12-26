import numpy as np,ctypes,pickle,cv2
from teile import G
lib=ctypes.CDLL('./ras.so');M=pickle.load(open('m.pkl','rb'))
GI={g:i+1 for i,g in enumerate(G)}
S=float(__import__('os').environ.get('MKS','1.6'));W=int(700*S);H=int(1745*S)   # Bildpunkte je mm
P=lambda a:a.ctypes.data_as(ctypes.c_void_p)
CACHE={}
def bild(view,teile,xf=None):
    Z=np.full((H,W),-1e9,np.float32);I=np.zeros((H,W),np.int32);N=np.zeros((H,W,3),np.float32);s=1 if view=='front' else -1
    for k,(g,i,v,n,f) in enumerate(M):
        if g not in teile: continue
        if xf:
            from koerper import normalen
            key=(xf.__qualname__,getattr(xf,'g',''),i)
            if key not in CACHE: q=xf(g,i,v);CACHE[key]=(q,normalen(q,f)*np.sign((normalen(v,f)*n).sum()))
            v,n=CACHE[key]
        q=np.stack([(v[:,0]*s+350)*S,(1705-v[:,2])*S,-v[:,1]*s],1).astype(np.float32);m=np.stack([n[:,0]*s,-n[:,2],-n[:,1]*s],1).astype(np.float32)
        q=np.ascontiguousarray(q);m=np.ascontiguousarray(m)
        lib.ras(P(q),P(m),P(f),ctypes.c_long(len(f)),k+1,W,H,P(Z),P(I),P(N))
    return Z,I,N
def netz(view,T):
    Z=np.full((H,W),-1e9,np.float32);I=np.zeros((H,W),np.int32);N=np.zeros((H,W,3),np.float32);s=1 if view=='front' else -1
    for v,n,f in T:
        q=np.ascontiguousarray(np.stack([(v[:,0]*s+350)*S,(1705-v[:,2])*S,-v[:,1]*s],1).astype(np.float32));m=np.ascontiguousarray(np.stack([n[:,0]*s,-n[:,2],-n[:,1]*s],1).astype(np.float32));f=np.ascontiguousarray(f)
        lib.ras(P(q),P(m),P(f),ctypes.c_long(len(f)),1,W,H,P(Z),P(I),P(N))
    return Z,I,N
if __name__=='__main__':
    col=np.random.default_rng(3).uniform(90,255,(len(M)+1,3));col[0]=30
    out=[]
    for v in('front','back'):
        Z,I,N=bild(v,[g for g in G if g!='_haut']);l=np.clip(.25+.75*(N@np.array([-.35,-.45,.82])),0,1.1)[...,None];out.append(np.clip(col[I]*np.where(I[...,None]>0,l,1),0,255))
        Z2,I2,N2=bild(v,['_haut']);l=np.clip(.2+.8*(N2@np.array([-.35,-.45,.82])),0,1.1)[...,None];out.append(np.clip(np.where(I2[...,None]>0,200*l,30),0,255).repeat(3,2) if l.shape[2]==3 else np.repeat(np.clip(np.where(I2[...,None]>0,200*l,30),0,255),3,2))
    cv2.imwrite('r1.png',cv2.resize(np.hstack(out).astype(np.uint8),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
