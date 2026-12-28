"""Haut an Gelenke binden, Muskeln zuschneiden, alles kompakt nach modell.bin/json schreiben"""
from scipy.spatial import cKDTree
import numpy as np,pickle,json,gzip,sys
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve
sm=lambda x:(lambda t:t*t*(3-2*t))(np.clip(x,0,1))
J=dict(huefte=(80,-93,820),knie=(76,-64,413),fuss=(72,-60,66),zeh=(92,-165,14),schulter=(160,-71,1326),ellb=(208,-64,1052),hand=(250,-115,818),dau=(284,-128,768),becken=(0,-62,905),brust=(0,-45,1105),hals=(0,-48,1392),kopf=(0,-52,1490),sc=(18,-78,1340))
J={k:np.array(v,float) for k,v in J.items()}
h_=np.array((12,-18,-81.));h_/=np.linalg.norm(h_);kn_=np.array([1,0,0.])-h_[0]*h_;kn_/=np.linalg.norm(kn_);pn_=np.cross(h_,kn_)
J['mcp']=J['hand']+90*h_;J['pip']=J['mcp']+42*h_;J['dip']=J['pip']+26*h_
z=np.load('haut.npz');v,f=z['v'].astype(float),z['f']
# alte Finger abschneiden (Daumen bleibt), Schnitt schließen
for s in(1,-1):
    q=v*[s,1,1]-J['hand'];ph,qu=q@h_,q@kn_;weg=(v[:,0]*s>190)&(ph>100)&(qu<43);behalt=~weg[f].any(1)
    if s==1: t=(v[:,0]>190)&(ph>112)&(qu>46);J['daut']=v[t].mean(0)+8*h_
    f=f[behalt];A_=sp.coo_matrix((np.ones(3*len(f)),(f.ravel(),f[:,[1,2,0]].ravel())),shape=(len(v),len(v)));_,la=sp.csgraph.connected_components(A_,directed=False);gr=np.bincount(la[f[:,0]]).argmax();f=f[la[f[:,0]]==gr]
    for _ in range(3):   # Zacken am Schnitt entfernen: Dreiecke mit zwei Randkanten
        e_=np.sort(np.stack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]],1),2).reshape(-1,2);_,iv,ct=np.unique(e_,axis=0,return_inverse=True,return_counts=True);f=f[(ct[iv.ravel()].reshape(-1,3)==1).sum(1)<2]
    kn2=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1);ge=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);_,iv,ct=np.unique(kn2,axis=0,return_inverse=True,return_counts=True);rand=ge[ct[iv.ravel()]==1];ri=np.unique(rand);print('Schnittrand',s,len(ri))
    d_=100-((v[ri]*[s,1,1]-J['hand'])@h_);v[ri]+=np.clip(d_,-25,25)[:,None]*h_*[s,1,1];mi=v[ri].mean(0)+4*h_*[s,1,1];v=np.vstack([v,mi]);f=np.vstack([f,np.c_[rand[:,1],rand[:,0],np.full(len(rand),len(v)-1)]])
q=np.unique(f);r=np.full(len(v),-1);r[q]=np.arange(len(q));v,f=v[q],r[f];n=len(v)
e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);W=sp.coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(n,n)).tocsr();W.data[:]=1;D=np.asarray(W.sum(1)).ravel();L=sp.diags(D)-W
# Schritt innen glätten
m=(np.abs(v[:,0])<66)&(v[:,2]>650)&(v[:,2]<800)&(v[:,1]<10);wg=nd=m.astype(float)
for _ in range(40): v=v-.5*wg[:,None]*((L@v)/D[:,None])
def komp(maske):
    A=W[maske][:,maske];k,l=sp.csgraph.connected_components(A);r=np.full(n,-1);r[np.where(maske)[0]]=l;return r,k
def harm(eins,null):
    fest=eins|null;i,j=np.where(~fest)[0],np.where(fest)[0];x=eins.astype(float);x[i]=spsolve(L[i][:,i].tocsc(),-L[i][:,j]@x[j]);return x
# Arme: unterhalb der Achsel eigene Zusammenhangsteile
r,k=komp((v[:,2]<1222)&(v[:,2]>500));arm={}
for s in(1,-1):
    t=int(np.argmax([((r==c)&(v[:,0]*s>255)).sum() for c in range(k)]));a=r==t;print('Arm',s,a.sum(),v[a].min(0).round(),v[a].max(0).round())
    d=(J['ellb']-J['schulter']);d/=np.linalg.norm(d);p=(v*[s,1,1]-J['schulter'])@d
    null=((r>=0)&~a)|(v[:,0]*s<112)|(v[:,2]<=500);arm[s]=harm(a&(p>118),null&~a)
bein={}
r,k=komp(v[:,2]<690)
for s in(1,-1):
    a=np.zeros(n,bool)
    for c in range(k):
        q=r==c
        if v[q][:,0].mean()*s>20 and v[q][:,2].min()<40: a|=q
    print('Bein',s,a.sum());bein[s]=harm(a&(v[:,2]<715),(v[:,2]>925)|(v[:,0]*s<-6)|(arm[1]>.02)|(arm[-1]>.02))
B=np.zeros((n,39))
def halb(w): return np.clip(1-2*w,0,1),1-np.abs(2*w-1),np.clip(2*w-1,0,1)
rumpf=np.ones(n)
for s,o in((1,5),(-1,16)):
    q=v*[s,1,1];a0,ah,a1=halb(arm[s]);rumpf-=(ah+a1);B[:,o+1]+=ah
    d=J['ellb']-J['schulter'];lu=np.linalg.norm(d);d/=lu;p=(q-J['schulter'])@d;g=J['hand']-J['ellb'];lf=np.linalg.norm(g);g/=lf;pf=(q-J['ellb'])@g
    ell=sm((p-lu+38)/76)          # Ellbogenübergang
    e0,eh,e1=halb(ell);tw=sm((p-60)/(lu-110));B[:,o+2]+=a1*e0*(1-tw);B[:,o+3]+=a1*e0*tw;B[:,o+4]+=a1*eh
    hd=sm((pf-lf+16)/34);tf=sm((pf-30)/(lf-70));B[:,o+5]+=a1*e1*(1-hd)*(1-tf);B[:,o+6]+=a1*e1*(1-hd)*tf
    h=J['mcp']-J['hand'];lh=np.linalg.norm(h);h/=lh;ph=(q-J['hand'])@h;ht=a1*e1*hd
    kn=np.array([1,0,0.])-h[0]*h;kn/=np.linalg.norm(kn);quer=(q-J['hand'])@kn;da=sm((quer-24-(ph<34)*30)/14)*sm((ph-22)/20)*(ph<118)
    g1=g2=np.zeros(n);B[:,o+7]+=ht*(1-da)*(1-g1);B[:,o+8]+=ht*(g1-g1*g2);B[:,o+9]+=ht*g1*g2;B[:,o+10]+=ht*da
    print('Hand',s,'Punkte',(ht>.5).sum(),'Daumen',((ht*da)>.5).sum())
for s,o in((1,27),(-1,33)):
    q=v*[s,1,1];a0,ah,a1=halb(bein[s]);rumpf-=(ah+a1);B[:,o]+=ah;d=J['knie']-J['huefte'];l=np.linalg.norm(d);d/=l;p=(q-J['huefte'])@d;k0,kh,k1=halb(sm((p-l+48)/96));B[:,o+1]+=a1*k0;B[:,o+2]+=a1*kh
    an=sm((95-q[:,2])/50);ze=sm((-120-q[:,1])/30)*(q[:,2]<70);B[:,o+3]+=a1*k1*(1-an);B[:,o+4]+=a1*k1*an*(1-ze);B[:,o+5]+=a1*k1*an*ze
rumpf=np.clip(rumpf,0,1);zz=v[:,2]
wa=sm((zz-865)/90);wt=sm((zz-1015)/170);wn=sm((zz-1375)/55);wh=sm((zz-1440-.35*(v[:,1]+50))/50)
B[:,0]+=rumpf*(1-wa);B[:,1]+=rumpf*(wa-wa*wt);B[:,4]+=rumpf*wh;B[:,3]+=rumpf*wn*(1-wh);t=rumpf*wa*wt*(1-wn)
for s,o in((1,5),(-1,16)):   # Schultergürtel
    q=v[:,0]*s;c=sm((q-55)/75)*sm((zz-1190)/90);B[:,o]+=t*c
B[:,2]+=t*(1-sm((np.abs(v[:,0])-55)/75)*sm((zz-1190)/90))
B/=B.sum(1,keepdims=True);i=np.argsort(-B,1)[:,:4];w=np.take_along_axis(B,i,1);w/=w.sum(1,keepdims=True);w8=np.round(w*255).astype(int);w8[:,0]+=255-w8.sum(1)
deck=np.maximum.reduce([.75*sm((zz-1395)/70),*[.9*B[:,[o+7,o+8,o+9,o+10]].sum(1) for o in(5,16)],*[.55*B[:,[o+4,o+5]].sum(1) for o in(27,33)]])
fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);N=np.zeros_like(v);[np.add.at(N,f[:,k],fn) for k in range(3)];N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
U=pickle.load(open('muskeln.pkl','rb'));KN=dict(P=0,A=1,T=2,N=3,S=5,U=8,F=10,H=12,L=28,M=30,B=31,K=39);GR=[]
mv,mn,mu,ms,mt,mf,un=[],[],[],[],[],[],[];off=0
def reord(f,nv):   # Reihenfolge für kleine Indexsprünge
    return f
for k,u in enumerate(U):
    vv,ff=u['v'].astype(float),u['f']
    if u['g']=='obliques': c=vv[ff];ff=ff[~((c[:,:,0].mean(1)<72)&(c[:,:,2].mean(1)>812))]
    if u['g']=='_shin': c=vv[ff];ff=ff[c[:,:,2].mean(1)>70]
    q=np.unique(ff);rr=np.full(len(vv),-1);rr[q]=np.arange(len(q));vv=vv[q];ff=rr[ff];fn=np.cross(vv[ff[:,1]]-vv[ff[:,0]],vv[ff[:,2]]-vv[ff[:,0]]);nn=np.zeros_like(vv);[np.add.at(nn,ff[:,k2],fn) for k2 in range(3)];nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9
    if u['g'] not in GR: GR.append(u['g'])
    mv.append(vv);mn.append(nn);mu+=[k]*len(vv);ms.append(u['s'][q]);mt.append(u['t'][q]);mf.append(ff+off);off+=len(vv);un.append(dict(g=u['g'],b0=KN[u['b0']],b1=KN[u['b1']],O=np.round(u['O'],1).tolist(),I=np.round(u['I'],1).tolist()))
mv,mn,ms,mt,mf=map(np.concatenate,(mv,mn,ms,mt,mf));print('Muskelpunkte',len(mv),'Dreiecke',len(mf),'Haut',n,len(f))

# --- Gliedmaßen-Muskeln folgen den Gelenken wie die Haut (Mischung je Punkt), übrige spannen gerade zwischen ihren Knochen ---
def armgew(q,a):
    B=np.zeros((len(q),39));o=5;a0,ah,a1=halb(a);B[:,o]+=a0;B[:,o+1]+=ah
    d=J['ellb']-J['schulter'];lu=np.linalg.norm(d);d/=lu;p=(q-J['schulter'])@d;g=J['hand']-J['ellb'];lf=np.linalg.norm(g);g/=lf;pf=(q-J['ellb'])@g
    e0,eh,e1=halb(sm((p-lu+38)/76));tw=sm((p-60)/(lu-110));B[:,o+2]+=a1*e0*(1-tw);B[:,o+3]+=a1*e0*tw;B[:,o+4]+=a1*eh
    hd=sm((pf-lf+16)/34);tf=sm((pf-30)/(lf-70));B[:,o+5]+=a1*e1*(1-hd)*(1-tf);B[:,o+6]+=a1*e1*(1-hd)*tf;B[:,o+7]+=a1*e1*hd;return B
def beingew(q,a):
    B=np.zeros((len(q),39));o=27;a0,ah,a1=halb(a);B[:,0]+=a0;B[:,o]+=ah;d=J['knie']-J['huefte'];l=np.linalg.norm(d);d/=l;p=(q-J['huefte'])@d;k0,kh,k1=halb(sm((p-l+48)/96));B[:,o+1]+=a1*k0;B[:,o+2]+=a1*kh
    an=sm((95-q[:,2])/50);B[:,o+3]+=a1*k1*(1-an);B[:,o+4]+=a1*k1*an;return B
def pa(q): d=J['ellb']-J['schulter'];d/=np.linalg.norm(d);return (q-J['schulter'])@d
def pb(q): d=J['knie']-J['huefte'];d/=np.linalg.norm(d);return (q-J['huefte'])@d
def rumpfgew(q):
    B=np.zeros((len(q),39));z=q[:,2];wa=sm((z-865)/90);wt=sm((z-1015)/170);B[:,0]=1-wa;B[:,1]=wa-wa*wt;B[:,2]=wa*wt;return B
VIA=dict(biceps=(202,-92,1052),triceps=(210,-30,1052),quads=(82,-112,418),hams=(80,-28,413),calves=(80,-28,413),_tendon=(120,-75,413))
mb=np.zeros((len(mv),4),int);mw=np.zeros((len(mv),4),int);mu=np.array(mu)
for k,u in enumerate(un):
    q=mu==k;x=mv[q];g=u['g'];G_=None
    if g in('biceps','triceps','forearms'): G_=armgew(x,sm((pa(x)+45)/75) if g!='forearms' else np.ones(len(x)))
    if g in('quads','hams','adductors','calves','_tendon','_shin','_bone'): G_=beingew(x,sm((pb(x)+(70 if g in('quads','_tendon') else -25))/(150 if g in('quads','_tendon') else 130)))
    if g in('glutes','abductors'):
        nah_=cKDTree(v[v[:,0]>-5]).query(x,k=6);we=1/(nah_[0]+4);we/=we.sum(1,keepdims=True);G_=beingew(x,(bein[1][v[:,0]>-5][nah_[1]]*we).sum(1))
    if g in('abs','obliques','lowback'): G_=rumpfgew(x)
    if g=='_bone': G_[:]=0;G_[:,29]=1
    u['h']=int(G_ is not None)
    if G_ is None: continue
    i4=np.argsort(-G_,1)[:,:4];w4=np.take_along_axis(G_,i4,1);w4/=w4.sum(1,keepdims=True);r=np.round(w4*255).astype(int);r[:,0]+=255-r.sum(1);mb[q]=i4;mw[q]=r
    if g in VIA and u['b0']!=u['b1'] and g not in('calves',): u['via']=VIA[g];u['vb']=9 if g in('biceps','triceps') else 29

# --- innerer Kern: Tiefe knapp unter der vordersten Muskelfläche ---
import numba as nb
@nb.njit(parallel=True,fastmath=True)
def strahl(P,R,A,E1,E2,mx):
    o=np.full(len(P),-1.);jj=np.full(len(P),-1)
    for i in nb.prange(len(P)):
        b=1e9;bj=-1;rx,ry,rz=R[i]
        for j in range(len(A)):
            tx=P[i,0]-A[j,0];ty=P[i,1]-A[j,1];tz=P[i,2]-A[j,2]
            if tx*tx+ty*ty+tz*tz>40000: continue
            px=ry*E2[j,2]-rz*E2[j,1];py=rz*E2[j,0]-rx*E2[j,2];pz=rx*E2[j,1]-ry*E2[j,0];de=E1[j,0]*px+E1[j,1]*py+E1[j,2]*pz
            if abs(de)<1e-9: continue
            u=(tx*px+ty*py+tz*pz)/de
            if u<0 or u>1: continue
            qx=ty*E1[j,2]-tz*E1[j,1];qy=tz*E1[j,0]-tx*E1[j,2];qz=tx*E1[j,1]-ty*E1[j,0];w=(rx*qx+ry*qy+rz*qz)/de
            if w<0 or u+w>1: continue
            t=(E2[j,0]*qx+E2[j,1]*qy+E2[j,2]*qz)/de
            if t>-6 and t<b: b=t;bj=j
        if b<mx: o[i]=max(b,0);jj[i]=bj
    return o,jj
Z=np.concatenate([mv[mf],mv[mf]*[-1,1,1]]);LI=np.array([u['h']==0 and u['g'] in('chest','fdelt','sdelt','rdelt','traps','lats') for u in un]);l1=np.tile(LI[mu][mf[:,0]],2);T=(Z[:,0].copy(),Z[:,1]-Z[:,0],Z[:,2]-Z[:,0]);hk,hj=strahl(v,-N,*T,48.);hu=np.where(hj>=0,np.tile(mu[mf[:,0]],2)[hj],-1);hl,_=strahl(v,-N,*[a[l1].copy() for a in T],48.);hk=np.where((hl>=0)&(hl<=hk+1),hk+np.where(np.isin(hu,[k for k,u in enumerate(un) if u['g']=='chest']),17,12),hk);h0=hk.copy();ok=hk>=0;print('Kern getroffen',ok.mean(),np.percentile(hk[ok],[5,50,95]))
x=np.where(ok,hk,0);wg=ok.astype(float)
for _ in range(60): x=np.where(ok,x,(W@x)/D);wg=np.where(ok,1,(W@wg)/D)
hk=x/np.maximum(wg,1e-6);hk=np.where(wg<1e-3,15,hk);hk=np.where(ok,hk,np.minimum(hk,15))
for _ in range(2): hk=np.maximum(hk,(W.multiply(hk)).max(1).toarray().ravel()*.92)
for _ in range(6): hk=.4*hk+.6*(W@hk)/D
hk=hk+4.5;fl=ok&np.isin(hu,[k for k,u in enumerate(un) if u['g'] in('obliques','_serr')]);hk=np.where(fl,np.minimum(hk,np.where(ok,h0,0)+3),hk);hk=np.clip(hk,5,60)
def finger(s,o,dp):
    P,Nn,Bi,Wi,Fc=[],[],[],[],[];SG=10
    for qc,r0,l3 in((-43,10.2,15),(-20,11.4,19),(4,12,21),(28,11.6,18)):
        l1,l2=42,26;T=[-8,-2,4,12,22,32,38,42,46,52,60,64,68,72,78];T=[t for t in T if t<l1+l2+l3-7];E=l1+l2+l3
        reihe=[(t,r0*(1-.20*max(t,0)/E)*(1+.05*np.exp(-((t-l1)/7)**2)+.04*np.exp(-((t-l1-l2)/6)**2)-.04*np.exp(-((t-22)/9)**2))) for t in T];re_=reihe[-1][1]
        t0=reihe[-1][0];reihe+=[(t0+(E-t0)*np.sin(x),re_*np.cos(x)) for x in(.5,.95,1.3)]+[(E,.3)];b0=len(P)
        for a,(t,r) in enumerate(reihe):
            for k in range(SG):
                w=2*np.pi*k/SG;nn=kn_*np.cos(w)*1.0+pn_*np.sin(w);P.append(J['mcp']+h_*t+kn_*qc+nn*r);Nn.append(nn if a<len(T) else nn*np.cos([.5,.95,1.3,1.57][a-len(T)])+h_*np.sin([.5,.95,1.3,1.57][a-len(T)]))
                g1,g2,g3=sm((t+6)/14),sm((t-l1+7)/14),sm((t-l1-l2+6)/12);Bi.append([o+7,o+8,o+9,dp]);Wi.append([1-g1,g1*(1-g2),g1*g2*(1-g3),g1*g2*g3])
        for a in range(len(reihe)-1):
            for k in range(SG): i0,i1=b0+a*SG+k,b0+a*SG+(k+1)%SG;Fc+=[[i0,i1,i1+SG],[i0,i1+SG,i0+SG]]
    P,Nn,Fc=np.array(P)*[s,1,1],np.array(Nn)*[s,1,1],np.array(Fc);A=P[Fc];g=np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]);
    if (g*Nn[Fc[:,0]]).sum()<0: Fc=Fc[:,[0,2,1]]
    return P,Nn,np.array(Bi),np.array(Wi),Fc
for _ in range(80):
    o_=hu<0
    if not o_.any(): break
    neu=hu.copy()
    for a_ in np.where(o_)[0]:
        nb_=hu[W.indices[W.indptr[a_]:W.indptr[a_+1]]];nb_=nb_[nb_>=0]
        if len(nb_): neu[a_]=np.bincount(nb_).argmax()
    hu=neu
hu=np.maximum(hu,0);lat=[k for k,u in enumerate(un) if u['g']=='lats'][0]
netz_=(np.maximum(B[:,6],B[:,17])>.12)&np.isin(hu,[k for k,u in enumerate(un) if u['g'] in('triceps','biceps')]);hu[netz_]=lat
d1_=(v*[np.sign(v[:,0])][0][:,None]**np.array([1,0,0])-J['schulter'])@((J['ellb']-J['schulter'])/np.linalg.norm(J['ellb']-J['schulter']));hu[(~ok)&(np.abs(v[:,0])>95)&(d1_>10)&(d1_<150)&(B[:,[7,8,18,19]].sum(1)<.95)&(zz<1300)&(zz>1050)]=lat
for s,o,dp in((1,5,41),(-1,16,42)):
    P_,N_,B_,W_,F_=finger(s,o,dp);f=np.vstack([f,F_+len(v)]);v=np.vstack([v,P_]);N=np.vstack([N,N_]);i=np.vstack([i,B_]);r=np.round(W_*255).astype(int);r[np.arange(len(r)),r.argmax(1)]+=255-r.sum(1);w8=np.vstack([w8,r]);m_=len(P_);deck=np.r_[deck,np.full(m_,.9)];hk=np.r_[hk,np.full(m_,6)];hu=np.r_[hu,np.zeros(m_,int)]
n=len(v);print('Haut mit Fingern',n,len(f),'w min',w8.min())
print('Achsel neutral',netz_.sum())
Q=19.5;teile=[];H={}
def pack(name,a,dt): a=np.ascontiguousarray(a.astype(dt));b=a.tobytes();b+=b'\0'*(-len(b)%4);H[name]=[sum(map(len,teile)),a.size,dt];teile.append(b)
def idx(name,f,nv):
    a=f.ravel().astype(np.int64);d=np.diff(a,prepend=0);pack(name,((d<<1)^(d>>63))&0xffff,'uint16')
pack('hv',np.round(v*Q).T,'int16');pack('hn',np.round(N*127).T,'int8');pack('hb',i.T,'uint8');pack('hw',w8.T,'uint8');pack('hd',np.round(deck*255),'uint8');pack('hu',hu,'uint8');pack('hk',np.round(hk*4),'uint8');idx('hf',f,n)
pack('mv',np.round(mv*Q).T,'int16');pack('mn',np.round(mn*127).T,'int8');pack('mu',mu,'uint8');pack('mb',mb.T,'uint8');pack('mw',mw.T,'uint8');pack('ms',np.round(ms*255),'uint8');pack('mt',np.round(mt*255),'uint8');idx('mf',mf,len(mv))
raw=b''.join(teile);json.dump(dict(H=H,U=un,J={k:x.tolist() for k,x in J.items()},Q=Q),open('modell.json','w'),separators=(',',':'));open('modell.bin','wb').write(raw);print('roh',len(raw),'gepackt',len(gzip.compress(raw,9)),'json',len(open('modell.json').read()))
