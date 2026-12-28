"""Geschlossene, einfache Haut: Körper (BodyParts3D) + glatter Hals + neutraler Kopf (ICT) -> Volumen -> Netz"""
import sys,os;os.environ['MKS']='1.6';sys.path[:0]=['/home/claude/work/kopf2','/home/claude/work/mk'];os.chdir('/home/claude/work/mk')
import numpy as np
from scipy import ndimage as nd
from numba import njit
import kantig
T=kantig.netzK('m')
V=2.5;O=np.array([-335.,-260.,-12.]);G=(268,132,672)
@njit
def male(v,f,g,O,V):
    for t in range(f.shape[0]):
        a=v[f[t,0]];b=v[f[t,1]]-a;c=v[f[t,2]]-a;n=int(max(np.sqrt((b*b).sum()),np.sqrt((c*c).sum()),np.sqrt(((b-c)**2).sum()))/(V*.45))+1
        for i in range(n+1):
            for j in range(n+1-i):
                p=(a+b*i/n+c*j/n-O)/V;x,y,z=int(p[0]),int(p[1]),int(p[2])
                if 0<=x<g.shape[0] and 0<=y<g.shape[1] and 0<=z<g.shape[2]: g[x,y,z]=1
g=np.zeros(G,np.uint8)
for v,f in T: male(v.astype(np.float64),f.astype(np.int64),g,O,V)
print('Oberfläche',g.sum())
k=nd.generate_binary_structure(3,1)
def innen_(c): l,n=nd.label(~c);return l!=l[0,0,0]
B=nd.binary_erosion(innen_(nd.binary_dilation(g>0,k,iterations=7)),k,iterations=7);A=nd.binary_erosion(innen_(nd.binary_dilation(g>0,k)|nd.binary_erosion(B,k,iterations=3)),k)
zz=np.arange(G[2])*V+O[2];xx=np.arange(G[0])*V+O[0];yy=np.arange(G[1])*V+O[1]
i=np.where((zz>1385)[None,None],B,A)
# Schritt glatt schließen
yf=np.where(i.any(1),yy[np.argmax(i,1)],np.nan);x0=60;ia,ib=np.argmin(np.abs(xx+x0)),np.argmin(np.abs(xx-x0))
for iz in np.where((zz>700)&(zz<885))[0]:
    z=zz[iz];q=.5*(yf[ia-4:ia+1,iz].mean()+yf[ib:ib+5,iz].mean())
    for ix in range(ia,ib+1):
        u=xx[ix]/x0;e=q-9*np.cos(u*np.pi/2)**2+(max(0,822-z)/45.)**2*(40+45*(1-u*u));w=np.clip((885-z)/18,0,1)*np.clip((1-abs(u))*4,0,1)
        if z<770: 
            pass
            continue
        o=yf[ix,iz];t=o*(1-w)+e*w;h=i[ix,:,iz]&(yy>t);i[ix,:,iz]=h|((yy>=t)&(yy<max(t,-70))&i[ix,:,iz].any())

for iz in np.where((zz>640)&(zz<774))[0]: i[np.ix_(np.abs(xx)<np.interp(zz[iz],[640,690,740,774],[3,17,26,33]),yy<np.interp(zz[iz],[640,774],[60,-6]),[iz])]=False
i[np.ix_(np.abs(xx)<3.9,np.ones(G[1],bool),(zz>480)&(zz<700))]=False   # Beine trennen
for iz in np.where((zz>1075)&(zz<1236))[0]:                              # Achsel öffnen
    c=np.interp(zz[iz],[1075,1110,1140,1170,1200,1236],[160,161,159,161,162,167]);i[np.abs(np.abs(xx)-c)<4.2,:,iz]=False
print('Volumen l',i.sum()*V**3/1e6)
s=nd.gaussian_filter(i.astype(np.float32),.9);sk=nd.gaussian_filter(i.astype(np.float32),2.2);w=np.clip((np.arange(G[2])*V+O[2]-1425)/40,0,1)[None,None];s=s*(1-w)+sk*w;w=np.exp(-((zz-785)/85)**4)[None,None]*np.exp(-(xx/85)**4)[:,None,None]*(yy<-40)[None,:,None];s=s*(1-w)+nd.gaussian_filter(i.astype(np.float32),3.6)*w
np.save('/home/claude/work/drei/vol.npy',s.astype(np.float32))
from skimage.measure import marching_cubes
v,f,_,_=marching_cubes(s,.5);v=v*V+O+V/2;print(len(v),len(f),v.min(0),v.max(0))
import trimesh
m=trimesh.Trimesh(v,f,process=False);p=m.split(only_watertight=False);m=max(p,key=lambda q:len(q.faces));print('Teile',len(p),len(m.faces),m.is_watertight)
# Hände fürs Vereinfachen vergrößern, damit Finger erhalten bleiben
v=np.array(m.vertices);h=np.clip((np.abs(v[:,0])-180+(-v[:,1]-75)*.6-25)/15,0,1)*np.clip((840-v[:,2])/30,0,1);sg=np.sign(v[:,0]);C=np.stack([sg*197,np.full(len(v),-115.),np.full(len(v),815.)],1);F_=1+1.3*h[:,None];u=C+(v-C)*F_
import fast_simplification as fs
u2,f2=u.astype(np.float32),m.faces.astype(np.int32)
for t in(300000,60000,13000): u2,f2=fs.simplify(np.ascontiguousarray(u2),np.ascontiguousarray(f2),target_reduction=1-t/len(f2),agg=5);print(t,len(f2))
from scipy.spatial import cKDTree
_,q=cKDTree(u).query(u2);v2=v[q]+(u2-u[q])/F_[q];f2=f2[:,::-1]
np.savez('/home/claude/work/drei/haut.npz',v=v2.astype(np.float32),f=f2);print('Netz',len(v2),len(f2),v2.min(0).round(),v2.max(0).round())
