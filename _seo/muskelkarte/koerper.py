import numpy as np
from render import M
def normalen(v,f):
    a=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);n=np.stack([sum(np.bincount(f[:,k],a[:,c],len(v)) for k in range(3)) for c in range(3)],1)
    return (n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-9)).astype(np.float32)
K={'f':[(0,.92),(100,.93),(300,.94),(450,.95),(620,1.02),(760,1.08),(850,1.09),(930,1.0),(1010,.86),(1070,.83),(1150,.86),(1230,.87),(1330,.86),(1385,.84),(1440,.86),(1480,.88),(1540,.92),(1660,.93)],
   'd':[(0,.96),(450,.97),(700,1.0),(850,1.02),(940,.98),(1040,.9),(1150,.92),(1330,.92),(1385,.92),(1430,.95),(1660,.96)]}
ARM={'f':(.80,.875,.985),'d':(.9,.925,.975)}   # Dicke, Lage an der Schulter, Lage an der Hand
BUSEN={'f':25,'d':0}
sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def form(g,v):
    if g=='m': return v
    v=v.copy();x,y,z=v[:,0].copy(),v[:,1].copy(),v[:,2].copy();ax=np.abs(x);s=np.sign(x)
    kz,kw=zip(*K[g]);k=np.interp(z,kz,kw)
    lim=np.interp(z,[820,1000,1180,1260,1330],[172,160,160,176,215]);w=sm((ax-lim+14)/28)*(z>640)*(z<1420)
    c=np.interp(z,[700,850,1080,1300],[272,255,212,198]);d,o,u=ARM[g];sh=np.interp(z,[850,1300],[u,o])
    v[:,0]=s*((ax*k)*(1-w)+(c*sh+(ax-c)*d)*w)
    if BUSEN[g]:
        vor=np.clip((-y-70)/50,0,1);r=np.where(z>1212,(z-1212)/62,(z-1212)/40);q=((ax-84)/52)**2+r**2
        v[:,1]=y-BUSEN[g]*vor*np.exp(-np.maximum(q,0)**1.6*1.1)
    return v.astype(np.float32)
_c={}
def haut(v,i):
    # Haut an Hüfte und Beinen etwas enger, damit die Muskeln den Körper ausfüllen (glatte Verformung um die Achsen)
    v=v.copy();x,y,z=v[:,0].copy(),v[:,1].copy(),v[:,2];w=1-sm((np.abs(x)-np.interp(z,[640,870,1000],[215,200,152]))/26)
    kt=np.interp(z,[850,900,990,1060,1200],[.95,.945,.95,.98,1]);kb=np.interp(z,[420,520,620,850],[1,.95,.9,.9]);t=sm((z-790)/90)
    c=np.sign(x)*np.interp(z,[400,800],[72,82]);bx=np.where(np.abs(x)>np.abs(c),c+(x-c)*kb,x)
    v[:,0]=x+w*(t*(x*kt)+(1-t)*bx-x);kk=t*kt+(1-t)*np.where(kb<1,kb,1);v[:,1]=y+w*((y+88)*kk-88-y);return v
def xform(g):
    def h(gr,i,v):
        if gr=='_haut': v=haut(v,i)
        if gr=='abs': v=v.copy();v[:,0]-=np.sign(v[:,0])*np.minimum(4,np.abs(v[:,0]))
        return form(g,v)
    h.g=g
    return h
def haar(g):
    """Kurzes Haar aus der Kopfhaut, dazu ein Dutt bei der Frau"""
    v,f=next((m[2],m[4]) for m in M if m[0]=='_haut');v=form(g,v)
    x,y,z=v.T;yk=y+80  # vorne negativ
    kopf=z>1440
    linie=np.interp(-y,[-60,-20,40,75,110,140],[1470,1484,1530,1545,1570,1580])
    t=sm((z-linie)/14)*kopf;n=normalen(v,f)
    w=np.arctan2(x,-(yk-10));no=np.sin(w*46+z*.12)*.6+np.sin(w*83-z*.2)*.4;dick={'m':5.5,'f':4,'d':5}[g]
    v2=v+n*(t*(dick+.55*no))[:,None];keep=(t[f].min(1)>.02);f2=f[keep]
    T=[(v2.astype(np.float32),normalen(v2,f2),f2)]
    if g=='f':
        a,b=np.meshgrid(np.linspace(0,np.pi,90),np.linspace(0,2*np.pi,180),indexing='ij');r=36*(1+.012*np.sin(17*b+7*a))
        q=np.stack([r*np.sin(a)*np.cos(b),r*np.sin(a)*np.sin(b)+22,r*np.cos(a)*.9+1655],-1).reshape(-1,3).astype(np.float32)
        ii=np.arange(89*179);p=(ii//179)*180+ii%179;F=np.concatenate([np.stack([p,p+180,p+1],1),np.stack([p+1,p+180,p+181],1)]).astype(np.int32)
        nn=normalen(q,F);nn*=np.sign(np.sum(nn*(q-q.mean(0)),1,keepdims=True));T.append((q,nn,F))
    return T
