import numpy as np,os,pickle
from teile import G
D='bp/assets/BodyParts3D_data/stl/'
def stl(p):
    b=open(p,'rb').read()
    n=int.from_bytes(b[80:84],'little')
    if len(b)==84+50*n: 
        t=np.frombuffer(b,dtype=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]),offset=84)['v'].reshape(-1,3).copy()
    else: t=np.array([l.split()[1:] for l in b.decode().splitlines() if l.lstrip().startswith('vertex')],np.float32)
    q,inv=np.unique(np.round(t,3),axis=0,return_inverse=True);f=inv.reshape(-1,3).astype(np.int32)
    fn=np.cross(q[f[:,1]]-q[f[:,0]],q[f[:,2]]-q[f[:,0]]);vn=np.zeros_like(q)
    for k in range(3): np.add.at(vn,f[:,k],fn)
    vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9
    return q.astype(np.float32),vn.astype(np.float32),f
M=[]
for g,L in G.items():
    for i in L:
        p=D+i+'.stl'
        if not os.path.exists(p): print('fehlt',g,i);continue
        v,n,f=stl(p);M.append((g,i,v,n,f))
    vv=[m for m in M if m[0]==g]
    print(g,len(vv),sum(len(m[4]) for m in vv),np.min([m[2].min(0) for m in vv],0).round(),np.max([m[2].max(0) for m in vv],0).round())
pickle.dump(M,open('m.pkl','wb'),protocol=4)
