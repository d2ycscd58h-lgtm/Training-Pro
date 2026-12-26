"""Neutraler Kopf mit echter Gesichtsform (Scan-Mittel), ohne Augen, Mund, Ohren, Haare. Für alle gleich, nur verschieden groß."""
import neutral
from neutral import *
_o=neutral._o
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve
from ziele import netz_,LM,F as FI
from gesicht import kompakt,cc,drei
KG={'m':(1.0,1643),'f':(.925,1640),'d':(.96,1641)}
_c={}
def grundkopf():
    if 'k' in _c: return _c['k']
    X,_=netz_('d',2.,aus={});X=b10(X,.97);lm=X[LM].copy();fa=FI[(FI<11248).all(1)];A,fk,_=kompakt(X,fa);A,fk=cc(A,fk);f=drei(fk);n=len(A)
    e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);W_=sp.coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(n,n)).tocsr();W_.data[:]=1;L=sp.diags(np.ones(n))-sp.diags(1/np.maximum(np.asarray(W_.sum(1)).ravel(),1))@W_
    # Ohren: glatte Fläche statt Muschel
    y0=lm[[0,16],1].mean();o=(A[:,2]>lm[33,2]-20)&(A[:,2]<lm[[19,24],2].mean()+14)&(A[:,1]>y0-2)&(A[:,1]<y0+66)&(np.abs(A[:,0])>38);Q=(L.T@L).tocsr();i,j=np.where(o)[0],np.where(~o)[0]
    A=A.copy();A[i]=np.stack([spsolve(Q[i][:,i].tocsc(),-Q[i][:,j]@A[j,c]) for c in range(3)],1)
    zu,zo_=lm[48:60,2].mean()-4,lm[[19,24],2].mean()+26;we=lambda z:np.abs(A[(np.abs(A[:,2]-z)<3)&(A[:,1]<y0+40)][:,0]).max();wu,wo=we(zu),we(zo_);t=np.clip((A[:,2]-zu)/(zo_-zu),0,1);lim=np.where((A[:,2]>zu)&(A[:,2]<zo_),wu+(wo-wu)*t+1.5*np.sin(np.pi*t)+3.4*np.exp(-((t-.46)/.17)**2)-.4*np.exp(-((t-.78)/.12)**2),1e3);print('Breite Kiefer/Schläfe',wu.round(1),wo.round(1))
    ax=np.abs(A[:,0]);A[:,0]=np.sign(A[:,0])*np.where(ax>lim-3,lim-3+3*np.tanh((ax-lim+3)/3),ax)
    # leicht glätten
    for _ in range(6): A=A-.5*(L@A)
    sw=(np.exp(-((A[:,2]-zo_)/20.)**2)*np.clip((np.abs(A[:,0])-46)/12,0,1)*np.clip((A[:,1]-y0+18)/14,0,1))[:,None]
    for _ in range(60): A=A-.5*sw*(L@A)
    _c['k']=(A,f,lm);return _c['k']
def netzK(g):
    T=netzN_(g);A,f,lm=grundkopf();s,top=KG[g];K=kopf(g);A=A*s;lm=lm*s;dz=top-A[:,2].max();A=A+[0,0,dz];lm=lm+[0,0,dz]
    k=K['kopf'][0];q=k[k[:,2]>1540][:,1];h=A[A[:,2]>1540][:,1];dy=(np.percentile(q,1)+q.max())/2-(np.percentile(h,1)+h.max())/2;A[:,1]+=dy;lm[:,1]+=dy
    ck=lm[8];zc=np.interp(A[:,1],[ck[1],ck[1]+38,ck[1]+75,ck[1]+150],[ck[2]-7,ck[2]+2,ck[2]+16,ck[2]+38]);hb={'m':56.,'f':48.5,'d':53.}[g];zj=lm[[4,12],2].mean();ok=((A[:,2]>zc)&~((A[:,2]<zj+20*s)&(np.abs(A[:,0])>hb-1)&(A[:,1]>lm[[3,13],1].mean()+2)))[f].all(1);_c['lm'+g]=lm;return [T[0],(A.astype(np.float32),f[ok].astype(np.int32))]
netzN_=neutral.netzN
def fuelle(Z,m):   # Fläche in der Maske glatt schließen (biharmonisch)
    ys,xs=np.where(m);y0,y1,x0,x1=ys.min()-4,ys.max()+5,xs.min()-4,xs.max()+5;z=Z[y0:y1,x0:x1].astype(float);mm=m[y0:y1,x0:x1];h,w=z.shape;n=h*w;D=lambda q:sp.diags([np.ones(q-1),-2*np.ones(q),np.ones(q-1)],[-1,0,1]);L=sp.kron(D(h),sp.eye(w))+sp.kron(sp.eye(h),D(w));Q=(L.T@L).tocsr();i,j=np.where(mm.ravel())[0],np.where(~mm.ravel())[0]
    v=z.ravel();v[i]=spsolve(Q[i][:,i].tocsc(),-Q[i][:,j]@v[j]);Z=Z.copy();Z[y0:y1,x0:x1]=v.reshape(h,w);return Z
def ansichtK(view,g,kante=1.):
    cz=1705-H/2/S;T=netzK(g);Z,I,N=male(T,0 if view=='front' else 180,S,W,H,0,cz);kp=I==2;I=(I>0).astype(np.int32);N=naht_glatt(N,I,S,karte.zz).astype(np.float32);lm=_c['lm'+g];s=KG[g][0]
    if view=='front':
        ell=lambda x,z,a,b:((np.abs((karte.xx-x)/a))**2.5+(np.abs((karte.zz-z)/b))**2.5)<1;kp=cv2.morphologyEx(kp.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))>0
        c=lm[48:60].mean(0);Z=fuelle(Z,ell(0,c[2]-1*s,40*s,19*s))                                   # Mund
        for q in(slice(36,42),slice(42,48)): c=lm[q].mean(0);Z=fuelle(Z,ell(c[0],c[2]+1*s,24*s,14*s))   # Augen
        
        for q,sg in((slice(36,42),-1),(slice(42,48),1)):   # Augenhöhlen flacher
            c=lm[q].mean(0);R_=((np.abs((karte.xx-c[0]-sg*1*s)/(31*s)))**2.4+(np.abs((karte.zz-c[2]-3*s)/(20*s)))**2.4);m=R_<1;Zf=fuelle(Z,m);Z=np.where(m,Z+(Zf-Z)*.50*np.clip((1-R_)/.35,0,1),Z)
        n0,n1=lm[27,2],lm[33,2];m=((np.abs(karte.xx)<np.interp(karte.zz,[n1-9*s,n1-2*s,n1+12*s,n0-6*s,n0+8*s],[15*s,25*s,24*s,13*s,8*s]))&(karte.zz>n1-9*s)&(karte.zz<n0+8*s));B0=fuelle(Z,m)
        # Nase: glatter Keil statt Nasenflügel und Löcher
        t=np.clip((n0+4*s-karte.zz)/(n0+4*s-(n1+7*s)),0,1);ab=np.clip((karte.zz-(n1-8*s))/(24*s),0,1);keil=(12.5*s)*t**1.15*sm(ab)*np.exp(-(np.abs(karte.xx)/((6.5+8.5*t)*s))**2.);Z=np.where(m,B0+keil,Z).astype(np.float32)
    # Normalen aus der Tiefe, dann ebene Flächen mit klaren Kanten
    Zg=karte.fuell(Z,kp,1.5*S);dy,dx=np.gradient(Zg);n=np.dstack([-dx*S,-dy*S,np.ones_like(dx)]);n/=np.linalg.norm(n,axis=2,keepdims=True);No=N/(np.linalg.norm(N,axis=2,keepdims=True)+1e-6);r=cv2.erode(kp.astype(np.uint8),np.ones((3,3),np.uint8),iterations=int(3.5*S)).astype(np.float32);r=gb(r,1.5*S)[...,None];n=No*(1-r)+n*r
    y=np.where(kp)[0];y0,y1=max(0,y.min()-4),y.max()+5;x=np.where(kp)[1];x0,x1=x.min()-4,x.max()+5;a=n[y0:y1,x0:x1].astype(np.float32);a[~kp[y0:y1,x0:x1]]=-3;f=a.copy();kl=.5;b=cv2.resize(a,None,fx=kl,fy=kl,interpolation=cv2.INTER_NEAREST)
    for _ in range(5): b=cv2.bilateralFilter(b,-1,.24,7.5*S*kl)
    f=cv2.resize(b,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC);f=cv2.GaussianBlur(f,(0,0),.7*S);w=.85*kante;t=np.where(kp[y0:y1,x0:x1][...,None],a*(1-w)+f*w,No[y0:y1,x0:x1]);ran=r[y0:y1,x0:x1];N[y0:y1,x0:x1]=t*ran+No[y0:y1,x0:x1]*(1-ran)
    kpf=kp.astype(np.float32)
    if view=='back': m_=(I>0).astype(np.float32);w=(np.exp(-((karte.zz-(1486 if g=='m' else 1496))/20)**2))[...,None];N=(N*(1-w)+gb(N*m_[...,None],8*S)/(gb(m_,8*S)[...,None]+1e-3)*w).astype(np.float32);Z=(Z*(1-w[...,0])+karte.fuell(Z,I>0,6*S)*w[...,0]).astype(np.float32)
    N=N.astype(np.float32);Z=Z.astype(np.float32)
    karte.bild=lambda v,t,xf=None:(Z.copy(),I.copy(),N.copy()) if t==['_haut'] else _o(v,t,xf);karte.haar=lambda g:[(np.zeros((3,3),np.float32)-9e3,np.zeros((3,3),np.float32),np.array([[0,1,2]],np.int32))]
    a=karte.ansicht(view,g);a['kp']=kpf;v=cv2.warpAffine(kpf,np.float32([[1,0,1.5*S],[0,1,11*S]]),(W,H));a['sch']=np.clip(gb(v,5*S)*1.25,0,1)*(1-gb(kpf,.5*S)) if view=='front' else kpf*0;return a
if __name__=='__main__':
    g=sys.argv[1]
    for v in('front','back'):
        a=ansichtK(v,g)
        for q in('glas','matt'): cv2.imwrite(f'/tmp/nk_{g}_{v}_{q}.png',malenN(a,probe.F,q).astype(np.uint8)[...,::-1])
