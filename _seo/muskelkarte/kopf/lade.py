"""ICT-FaceKit Light (USC ICT, MIT) laden und zwischenspeichern"""
import numpy as np,glob,os
D='/home/claude/work/ict/fk/FaceXModel/'
def v(p): return np.array([l.split()[1:4] for l in open(p) if l[:2]=='v '],np.float32)
if not os.path.exists('/home/claude/work/kopf2/ict.npz'):
    N=v(D+'generic_neutral_mesh.obj');F=[];m=[];cur='';UV=[];FT=[]
    for l in open(D+'generic_neutral_mesh.obj'):
        if l[:7]=='usemtl ': cur=l.split()[1]
        elif l[:3]=='vt ': UV.append([float(x) for x in l.split()[1:3]])
        elif l[:2]=='f ':
            a=[x.split('/') for x in l.split()[1:]];q=[int(x[0])-1 for x in a];t=[int(x[1])-1 for x in a];q=q if len(q)==4 else q+[q[2]];t=t if len(t)==4 else t+[t[2]];F.append(q);FT.append(t);m.append(cur)
    I=np.stack([v(D+f'identity{i:03d}.obj')-N for i in range(100)]);E={os.path.basename(p)[:-4]:v(p)-N for p in glob.glob(D+'*.obj') if 'identity' not in p and 'generic' not in p}
    np.savez('/home/claude/work/kopf2/ict.npz',N=N,F=np.array(F),FT=np.array(FT),UV=np.array(UV,np.float32),m=np.array(m),I=I,**{'E_'+k:x for k,x in E.items()})
z=np.load('/home/claude/work/kopf2/ict.npz');N,F,MAT=z['N'],z['F'],z['m'];I=z['I'];E={k[2:]:z[k] for k in z.files if k[:2]=='E_'}
if __name__=='__main__': print(N.min(0),N.max(0),N[:9409].min(0),N[:9409].max(0),I.shape,np.abs(I).max((1,2))[:12].round(2),(F[:,3]==F[:,2]).sum())
