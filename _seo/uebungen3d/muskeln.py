"""Muskeln der linken Seite: vereinfachen, Faserkoordinaten (s quer, t längs) und Ursprung/Ansatz-Linien"""
import numpy as np,pickle,json
import fast_simplification as fs
M={m[1]:m for m in pickle.load(open('/home/claude/work/mk/m.pkl','rb'))}
# Kennung: (Gruppe, FMA, Modus, Richtung zum Ansatz, Knochen Ursprung, Knochen Ansatz, Feinheit)
E=[('chest','FMA34691','fan',(1,.1,-.4),'T','U',1.6),('chest','FMA79980','fan',(1,.1,0),'T','U',1.8),('chest','FMA45875','fan',(1,.1,.6),'T','U',1.4),
('fdelt','FMA34681','fan',(.3,0,-1),'S','U',1.3),('sdelt','FMA34683','fan',(.2,0,-1),'S','U',1.3),('rdelt','FMA34685','fan',(.3,-.2,-1),'S','U',1.3),
('traps','FMA33587','strip',(1,-.2,-.5),'N','S',1.),('traps','FMA33585','strip',(1,-.3,0),'T','S',1.),('traps','FMA33583','strip',(1,-.2,1.),'T','S',1.),
('biceps','FMA37685','spin',(0,0,-1),'U','F',1.4),('biceps','FMA37687','spin',(0,0,-1),'U','F',1.4),('biceps','FMA37669','spin',(0,0,-1),'U','F',1.),
('triceps','FMA37696','spin',(0,0,-1),'U','F',1.2),('triceps','FMA37698','spin',(0,0,-1),'U','F',1.4),('triceps','FMA37700','spin',(0,0,-1),'U','F',1.4),('fdelt','FMA37666','spin',(1,0,-1),'S','U',.7),
*[('forearms',i,'spin',(.25,-.3,-1),'F','H',.8) for i in('BP44','FMA38461','FMA38487','FMA38496','FMA38499','FMA38502','FMA38618','FMA38639')],
('abs','FMA13378','strip',(0,0,1),'P','T',1.),('obliques','FMA13337','strip',(-.35,0,-1),'T','P',.8),('lats','FMA13359','fan',(1,-.5,1),'T','U',1.),
('midback','FMA32548','fan',(1,-.2,.5),'S','U',1.),('midback','FMA32552','fan',(1,-.4,.6),'S','U',1.),('midback','FMA32554','fan',(1,-.2,.6),'S','U',.8),('midback','FMA13382','strip',(1,0,-.6),'T','S',.7),
('lowback','FMA22741','strip',(0,0,1),'P','T',.6),('lowback','FMA22743','strip',(0,0,1),'P','T',.6),
('glutes','FMA22329','strip',(1,-.2,-1.),'P','L',1.2),('abductors','FMA22331','fan',(.4,0,-1),'P','L',1.),('abductors','FMA22426','spin',(.1,0,-1),'P','L',.8),
*[('adductors',i,'strip',(.5,.2,-1),'P','L',.7) for i in('FMA22454','FMA22457','FMA22460','FMA43884','FMA43887')],
*[('quads',i,'spin',(0,0,-1),'L','K',1.1) for i in('FMA38929','FMA38931','FMA38933','FMA38935')],('quads','FMA22355','spin',(-.3,0,-1),'P','M',.8),
*[('hams',i,'spin',(0,0,-1),'L','M',1.) for i in('FMA22359','FMA22449','FMA45889','FMA45892')],
*[('calves',i,'spin',(0,.1,-1),'M','B',1.) for i in('FMA45958','FMA45961','FMA22559')],('_tendon','FMA58777','spin',(0,.1,-1),'L','M',.6),
('_serr','FMA13399','strip',(.4,.6,.4),'T','T',.8),('_neck','FMA13409','spin',(.2,.6,1),'T','N',.8),('_neck','FMA22729','strip',(0,.1,1),'T','N',.5),
('_shin','FMA22545','spin',(-.1,-.1,-1),'M','B',.8),('_shin','FMA22549','spin',(0,-.1,-1),'M','B',.7),('_shin','FMA22553','spin',(0,.1,-1),'M','B',.7),('_bone','FMA24487','rigid',(0,0,-1),'K','K',.8)]
def flaeche(v,f): return np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),axis=1).sum()/2
def verein(v,f,ziel):
    v,f=v.astype(np.float32),f.astype(np.int32)
    while len(f)>ziel*1.12:
        z=max(ziel,len(f)//6);n0=len(f);v,f=fs.simplify(np.ascontiguousarray(v),np.ascontiguousarray(f),target_reduction=1-z/len(f),agg=6)
        if len(f)>n0*.97: break
    return v,f
NS=8
def linien(v,mode,e):
    e=np.array(e,float);e/=np.linalg.norm(e);n=len(v)
    if mode=='rigid': c=v.mean(0);return np.zeros(n),np.full(n,.5),np.repeat((c-e*10)[None],NS,0),np.repeat((c+e*10)[None],NS,0)
    if mode=='spin':
        p=v@e;a=v[p<=np.quantile(p,.04)].mean(0);b=v[p>=np.quantile(p,.96)].mean(0);d=(b-a)/np.linalg.norm(b-a);r=v-a;q=r-(r@d)[:,None]*d;_,_,w=np.linalg.svd(q-q.mean(0),full_matrices=False);c=q@w[0];lo,hi=np.quantile(c,[.03,.97]);return np.clip((c-lo)/(hi-lo),0,1),np.clip((r@d)/np.linalg.norm(b-a),0,1),np.repeat(a[None],NS,0),np.repeat(b[None],NS,0)
    if mode=='fan':
        p=v@e;tip=v[p>=np.quantile(p,.985)].mean(0);r=v-tip;d=np.linalg.norm(r,axis=1);fern=d>np.quantile(d,.35);u=r[fern]/d[fern][:,None];m=u.mean(0);m/=np.linalg.norm(m)
        q=u-(u@m)[:,None]*m;_,_,w=np.linalg.svd(q-q.mean(0),full_matrices=False);qa=w[0]
        if abs(qa[2])>.3 and qa[2]<0 or abs(qa[2])<=.3 and qa[0]<0: qa=-qa
        a=np.arctan2(r@qa,-(r@-m));lo,hi=np.quantile(a[fern],[.03,.97]);s=np.clip((a-lo)/(hi-lo+1e-6),0,1);S=np.linspace(0,1,NS);Op=[]
        for k in S:
            g=np.where((np.abs(s-k)<.11)&(d>np.quantile(d,.2)))[0];D=d[g];x=g[D>=np.quantile(D,.9)];Op.append(v[x].mean(0))
        Op=np.array(Op);Op[1:-1]=(Op[:-2]+2*Op[1:-1]+Op[2:])/4;Ip=np.repeat(tip[None],NS,0)
    else:
        c=v.mean(0);r=v-c;q=r-(r@e)[:,None]*e;_,_,w=np.linalg.svd(q,full_matrices=False);qa=w[0];qa=qa if qa[np.argmax(abs(qa))]>0 else -qa;a=r@qa;lo,hi=np.quantile(a,[.03,.97]);s=np.clip((a-lo)/(hi-lo),0,1);p=r@e;Op,Ip=[],[]
        for k in np.linspace(0,1,NS):
            g=np.abs(s-k)<.12;P=p[g];V=v[g];Op.append(V[P<=np.quantile(P,.08)].mean(0));Ip.append(V[P>=np.quantile(P,.92)].mean(0))
        Op,Ip=np.array(Op),np.array(Ip)
        for A in(Op,Ip): A[1:-1]=(A[:-2]+2*A[1:-1]+A[2:])/4
    i=np.minimum((s*(NS-1)).astype(int),NS-2);w=(s*(NS-1)-i)[:,None];O=Op[i]*(1-w)+Op[i+1]*w;J=Ip[i]*(1-w)+Ip[i+1]*w;d=J-O;t=((v-O)*d).sum(1)/(d*d).sum(1);return s,np.clip(t,0,1),Op,Ip
if __name__=='__main__':
    U=[];ges=0
    for g,i,mode,e,b0,b1,fein in E:
        _,_,v,n,f=M[i]
        if g=='forearms':   # Sehnen in den Fingern weglassen
            k=v[:,2]>812;f=f[k[f].all(1)];q=np.unique(f);r=np.full(len(v),-1);r[q]=np.arange(len(q));v,f=v[q],r[f]
        if v[:,0].mean()<0: print('rechts?',i)
        A=flaeche(v,f);z=int(np.clip(A/95*fein,90,1500));v,f=verein(v,f,z);s,t,Op,Ip=linien(v,mode,e);ges+=len(f);L=np.linalg.norm(Op-Ip,axis=1).mean()
        U.append(dict(g=g,id=i,b0=b0,b1=b1,v=v,f=f,s=s,t=t,O=Op,I=Ip));print(f'{g:9s}{i:9s} {len(v):5d} {len(f):5d}  Fläche {A/100:.0f} cm²  Länge {L:.0f}  O {Op[0].round()} .. {Op[-1].round()}  I {Ip[0].round()} .. {Ip[-1].round()}')
    print('Dreiecke links',ges,'Punkte',sum(len(u['v']) for u in U));pickle.dump(U,open('muskeln.pkl','wb'))
