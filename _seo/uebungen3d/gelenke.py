import sys;sys.path.insert(0,'/home/claude/work/mk')
import numpy as np,os
os.chdir('/home/claude/work/mk')
def stl(i):
    b=open(f'bp/assets/BodyParts3D_data/stl/{i}.stl','rb').read();n=int.from_bytes(b[80:84],'little')
    if len(b)==84+50*n: t=np.frombuffer(b,dtype=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]),offset=84)['v'].reshape(-1,3).copy()
    else: t=np.array([l.split()[1:] for l in b.decode().splitlines() if l.lstrip().startswith('vertex')],np.float32)
    q,inv=np.unique(np.round(t,3),axis=0,return_inverse=True);return q,inv.reshape(-1,3)
def kugel(p):
    A=np.c_[2*p,np.ones(len(p))];s=np.linalg.lstsq(A,(p**2).sum(1),rcond=None)[0];return s[:3],np.sqrt(s[3]+s[:3]@s[:3])
if __name__=='__main__':
    for n,i in dict(clav=13323,scap=13396,hum=23131,rad=23465,ulna=23468,hip=16587).items():
        v,f=stl(f'FMA{i}');print(n,len(v),v.min(0).round(),v.max(0).round())
        if n=='hum':
            t=v[v[:,2]>v[:,2].max()-45];m=t[t[:,0]<np.median(t[:,0])];print('  Kopf',*[np.round(x,1) for x in kugel(m)]);b=v[v[:,2]<v[:,2].min()+25];print('  Ellbogen',b.min(0).round(),b.max(0).round(),b.mean(0).round())
    for n,i in dict(fem=24475,tib=24478,fib=24481,tal=24483,pat=24487,mc3=24469,pp=23942).items():
        v,f=stl(f'FMA{i}');print(n,len(v),v.min(0).round(),v.max(0).round())
        if n=='fem':
            t=v[(v[:,2]>v[:,2].max()-40)];m=t[t[:,0]<np.percentile(t[:,0],45)];print('  Kopf',*[np.round(x,1) for x in kugel(m)]);b=v[v[:,2]<v[:,2].min()+30];print('  Knie',b.min(0).round(),b.max(0).round(),b.mean(0).round())
        if n=='tib': b=v[v[:,2]<v[:,2].min()+25];print('  Knöchel',b.mean(0).round())
