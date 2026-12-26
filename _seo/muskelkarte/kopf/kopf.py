"""Europäische Köpfe (MakeHuman, CC0) auf den Körper setzen"""
import numpy as np,sys,os
sys.path.insert(0,'/home/claude/work/mk')
from scipy.spatial import cKDTree
MH='/home/claude/work/kopf/mh/makehuman/data/'
V,FA,GR=[],[],{};g=None
for l in open(MH+'3dobjs/base.obj'):
    if l[:2]=='v ': V.append([float(x) for x in l.split()[1:4]])
    elif l[:2]=='g ': g=l.split()[1]
    elif l[:2]=='f ': GR.setdefault(g,[]).append([int(x.split('/')[0])-1 for x in l.split()[1:]])
V=np.array(V)
def ziel(n,w=1.):
    d=np.zeros_like(V)
    for l in open(MH+'targets/'+n+'.target'):
        if l[0]=='#' or not l.strip(): continue
        a=l.split();d[int(a[0])]=[float(x) for x in a[1:4]]
    return d*w
def grund(g):
    f=lambda s:ziel(f'macrodetails/caucasian-{s}-young')+ziel(f'macrodetails/universal-{s}-young-averagemuscle-averageweight')
    m={'m':1.,'f':0.,'d':.5}[g];return V+m*f('male')+(1-m)*f('female')
def cc(v,F):
    """Catmull-Clark für Vierecke (offene Ränder erlaubt)"""
    F=np.array(F);n=len(v);fp=v[F].mean(1);E=np.stack([F,np.roll(F,-1,1)],-1).reshape(-1,2);fi=np.repeat(np.arange(len(F)),4);k=np.sort(E,1);u,inv,cnt=np.unique(k,axis=0,return_inverse=True,return_counts=True);inv=inv.ravel()
    mid=v[u].mean(1);s=np.zeros((len(u),3));np.add.at(s,inv,fp[fi]);inn=cnt==2;ep=mid.copy();ep[inn]=(v[u[inn]].sum(1)+s[inn])/4
    val=np.zeros(n);Q=np.zeros((n,3));np.add.at(Q,F.ravel(),np.repeat(fp,4,0));np.add.at(val,F.ravel(),1);Rm=np.zeros((n,3));ec=np.zeros(n)
    for j in(0,1): np.add.at(Rm,u[:,j],mid);np.add.at(ec,u[:,j],1)
    rand=np.zeros(n,bool);rand[u[~inn].ravel()]=1;nv=v.copy();ok=(val>0)&~rand;a=val[ok][:,None];nv[ok]=(Q[ok]/a+2*Rm[ok]/ec[ok][:,None]+(a-3)*v[ok])/a
    B=np.zeros((n,3));bc=np.zeros(n)
    for j in(0,1): np.add.at(B,u[~inn][:,j],mid[~inn]);np.add.at(bc,u[~inn][:,j],1)
    r=rand&(bc>0);nv[r]=(B[r]/bc[r][:,None]+v[r])/2
    e=inv.reshape(-1,4)+n;f0=np.arange(len(F))+n+len(u);G=np.concatenate([np.stack([F[:,i],e[:,i],f0,e[:,i-1]],1) for i in range(4)])
    return np.concatenate([nv,ep,fp]),G
def drei(F): F=np.array(F);return np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]).astype(np.int32)
def kompakt(v,F):
    F=np.array(F);u,i=np.unique(F,return_inverse=True);return v[u],i.reshape(F.shape),u
if __name__=='__main__':
    for g in 'mfd':
        v=grund(g);b=np.unique(np.array(GR['body']));print(g,'Höhe',np.ptp(v[b][:,1]).round(2),'oben',v[b][:,1].max().round(2));h=b[v[b][:,1]>v[b][:,1].max()-3.2];print(v[h].min(0).round(2),v[h].max(0).round(2))
    print({k:len(GR[k]) for k in GR if 'eye' in k or 'hair' in k})
