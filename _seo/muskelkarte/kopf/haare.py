"""Frisuren aus einzelnen Strähnen"""
from setzen import *
from scipy.ndimage import gaussian_filter,map_coordinates
FARBE={'m':(64,49,40),'f':(156,117,76),'d':(82,56,43)}
rg=np.random.default_rng(7)
class Schaedel:
    """Kopfoberfläche als Radius über Azimut (0 vorne, + rechts im Bild) und Höhe, ohne Ohren"""
    def __init__(s,k,top):
        s.C=np.array([0,(k[k[:,2]>top-120][:,1].min()+k[k[:,2]>top-120][:,1].max())/2+4,top-92.]);d=k-s.C;r=np.linalg.norm(d,axis=1);az=np.arctan2(d[:,0],-d[:,1]);el=np.arcsin(d[:,2]/r)
        ohr=(np.abs(az)>1.15)&(np.abs(az)<2.0)&(d[:,2]<18)&(d[:,2]>-62)&(np.abs(d[:,0])>74);s.na,s.ne=144,90;G=np.zeros((s.ne,s.na));c=np.zeros_like(G);ok=~ohr&(el>-1.1)
        ia=((az+np.pi)/(2*np.pi)*s.na).astype(int)%s.na;ie=((el+np.pi/2)/np.pi*s.ne).astype(int).clip(0,s.ne-1);np.add.at(G,(ie[ok],ia[ok]),r[ok]);np.add.at(c,(ie[ok],ia[ok]),1)
        f=lambda a:gaussian_filter(a,(1.6,1.6),mode=('nearest','wrap'));s.G=f(G)/np.maximum(f(c),1e-6)
        for _ in range(3):
            x=c>0;s.G=np.where(f(c)>1e-3,s.G,gaussian_filter(s.G,(3,3),mode=('nearest','wrap')))
        s.top=top;s.br=np.abs(k[(k[:,2]>top-75)&(k[:,2]<top-60)][:,0]).max()
    def R(s,az,el): return map_coordinates(s.G,[(el+np.pi/2)/np.pi*s.ne-.5,(az+np.pi)/(2*np.pi)*s.na-.5],order=1,mode='grid-wrap')
    def P(s,az,el,h=0): r=s.R(az,el)+h;return s.C+np.stack([np.sin(az)*np.cos(el)*r,-np.cos(az)*np.cos(el)*r,np.sin(el)*r],-1)
def haarlinie(az,stil):
    """tiefste Höhe (Elevation) mit Haar je Azimut"""
    a=np.abs(np.degrees(az));t={'m':[(0,32),(20,33),(36,37),(50,29),(62,14),(70,-8),(78,-14),(86,2),(100,10),(112,4),(124,-22),(180,-34)],
      'f':[(0,35),(20,34),(40,30),(55,18),(66,2),(74,-10),(82,-6),(92,8),(106,4),(120,-20),(180,-36)]}['m' if stil=='m' else 'f'];x,y=zip(*t);return np.radians(np.interp(a,x,y))
def wurzeln(n,stil):
    az=rg.uniform(-np.pi,np.pi,n*3);el=np.arcsin(rg.uniform(-.75,1,n*3));k=el>haarlinie(az,stil)+rg.normal(0,.018,n*3);return az[k][:n],el[k][:n]
def buendel(az,el,m):
    """Strähnen: je Haar der Index eines Leithaars"""
    p=np.stack([np.sin(az)*np.cos(el),np.cos(az)*np.cos(el),np.sin(el)],1);i=rg.choice(len(az),m,replace=False);return i[cKDTree(p[i]).query(p)[1]]
def grosskreis(a0,e0,a1,e1,t):
    f=lambda a,e:np.stack([np.sin(a)*np.cos(e),-np.cos(a)*np.cos(e),np.sin(e)],-1);p,q=f(a0,e0),f(a1,e1);w=np.arccos(np.clip((p*q).sum(-1),-1,.99999))[...,None];return (np.sin((1-t)*w)*p+np.sin(t*w)*q)/np.sin(w)
def richt(d): return np.arctan2(d[...,0],-d[...,1]),np.arcsin(np.clip(d[...,2],-1,1))
def straehnen(g,K):
    k,f,n=K['kopf'];S=Schaedel(k,K['top']);L=[]
    m=16;t=np.linspace(0,1,m)
    def buschen(Pt,b,fak,frizz):   # zur Leitsträhne ziehen, etwas Unruhe
        z=Pt[b];w=(fak*t**1.1)[None,:,None];Pt=Pt*(1-w)+(z+ (Pt[:,:1]-z[:,:1])*.35)*w;ph=rg.uniform(0,6.28,(len(Pt),1,3));am=rg.normal(0,1,(len(Pt),1,3))
        return Pt+frizz*am*np.sin(t[None,:,None]*rg.uniform(2,6,(len(Pt),1,1))+ph)*t[None,:,None]
    if g=='m':
        az,el=wurzeln(24000,'m');a=np.abs(az);oben=sm((el-np.interp(np.degrees(a),[0,40,70,110,180],np.radians([18,24,42,48,46])))/.30)
        vorn=np.clip(np.cos(az),0,1)*np.cos(el);p0=S.P(az,el);nr=p0-S.C;nr/=np.linalg.norm(nr,axis=1)[:,None]
        lg=9+oben*(30+40*vorn)+rg.normal(0,1.5,len(az));ro=np.array([.36,.90,.0])*np.ones((len(az),1));rs=np.stack([0*az,.62+0*az,-.75+0*az],1);rt=rs*(1-oben[:,None])+ro*oben[:,None]
        P_=[p0];d=nr*(.22+1.9*oben*(.2+.8*vorn))[:,None]+rt*(.6-.45*oben*vorn)[:,None];d/=np.linalg.norm(d,axis=1)[:,None];p=p0;hoch=2.4+oben*(9+27*vorn)
        for j in range(1,m):
            d=d+rt*(.17+.13*oben)[:,None];d[:,2]-=.05*oben;d/=np.linalg.norm(d,axis=1)[:,None];p=p+d*(lg/(m-1))[:,None];q=p-S.C;r=np.linalg.norm(q,axis=1);A_,E_=richt(q/r[:,None]);rs_=S.R(A_,E_);hb=hoch*np.interp(np.abs(p[:,0])/S.br,[0,.55,.95,1.2],[1,.95,.55,.3]);p=S.C+q/r[:,None]*np.clip(r,rs_+1.0+1.6*oben,rs_+hb+1.2)[:,None];P_.append(p)
        X_=np.stack(P_,1);b=buendel(az,el,420);Y_=buschen(X_,b,.78,1.1);Z0=buschen(X_,b,.12,.4);o3=oben[:,None,None];L.append((Y_*o3+Z0*(1-o3),1.05,'haar'))
    if g=='f':
        # Mittelscheitel: von der Mitte zu beiden Seiten, über die Ohren nach hinten, tief im Nacken geflochten
        az,el=wurzeln(26000,'f');q=S.P(az,el);k_=(np.abs(q[:,0])>1.0)|(q[:,1]>S.C[1]-38);az,el,q=az[k_],el[k_],q[k_];sg=np.sign(q[:,0]);aa=np.abs(az);n_=len(az)
        ri=lambda a,e:np.stack([np.sin(a)*np.cos(e),-np.cos(a)*np.cos(e),np.sin(e)],-1)
        A1=np.radians(-168);E1=np.radians(-27);p0=ri(az,el);p2=ri(A1+np.radians(rg.normal(0,3,n_)),E1+np.radians(rg.normal(0,3,n_)))
        hi=np.clip(aa/np.pi,0,1);ca=np.radians(np.interp(np.degrees(aa),[0,30,60,90,130,180],[84,88,98,112,140,168]));ce=np.minimum(np.radians(np.interp(np.degrees(el),[-40,0,25,45,70,90],[-22,-4,10,22,34,38])),el+.1);ce=np.where(aa>2.,el*.45+E1*.4,ce)
        p1=ri(sg*ca,ce);tt=t[None,:,None];D=(1-tt)**2*p0[:,None]+2*tt*(1-tt)*p1[:,None]*1.15+tt**2*p2[:,None];D/=np.linalg.norm(D,axis=2,keepdims=True);A_,E_=richt(D)
        oben=np.clip(np.sin(el),0,1)[:,None];h=1.6+(7.5+8*oben)*np.sin(np.pi*np.clip(t*.93+.03,0,1))[None]**.6+rg.uniform(0,2.6,n_)[:,None]*np.clip(t*6,.25,1)[None];b=buendel(az,el,620)
        L.append((buschen(S.P(A_,E_,h),b,.30,.45),1.05,'haar'))
        # zwei lockere, wellige Strähnen vor den Ohren
        lm=K['lm'];wo=np.abs(lm[[0,16],0]).mean()
        for s_ in(-1,1):
            nn=105;a0=s_*np.radians(rg.uniform(31,41,nn));e0=haarlinie(a0,'f')+rg.uniform(.02,.10,nn);st=S.P(a0,e0,3);zz_=np.array([lm[36,2]+6,lm[33,2]+2,lm[48,2]+0,lm[8,2]+6,lm[8,2]-14]);yy_=lm[[36],1].mean()+np.array([10,16,15,12,8.]);xx_=s_*np.array([wo+0,wo+6,wo+1,wo+6,wo+1])
            u_=np.linspace(0,1,30);q_=rg.normal(0,1,(nn,2));kn_=np.concatenate([st[:,None],np.broadcast_to(np.stack([xx_,yy_,zz_],-1)[None],(nn,5,3))+np.stack([q_[:,:1]*np.array([1.1,1.5,1.5,2.0,2.6]),q_[:,1:]*np.array([1.1,1.5,1.8,2.2,2.8]),0*q_[:,:1]*np.ones(5)],-1)],1)
            Pz=CubicSpline(np.array([0,.2,.4,.62,.82,1.]),kn_,axis=1)(u_);ls=rg.uniform(.58,1,nn);Pz=np.stack([np.stack([np.interp(u_*l_,u_,Pz[h_,:,c_]) for c_ in range(3)],-1) for h_,l_ in enumerate(ls)]);L.append((Pz,.85,'haar'))
        # geflochtener Zopf über die Schulter nach vorne
        v=K['haut'][0][:K['nk']];an=S.P(np.array([A1]),np.array([E1]),8)[0]
        def vor_(x,z): q=v[(np.abs(v[:,0]-x)<9)&(np.abs(v[:,2]-z)<7)];return q[:,1].min()
        W_=[an+[2,0,3],[an[0]-20,an[1]+1,an[2]-24],[-62,S.C[1]+44,1432],[-82,S.C[1]+12,1417]]+[[x,min(vor_(x,z)-10,S.C[1]-2),z+3] for x,z in((-88,1390),(-88,1362),(-84,1334),(-80,1306),(-77,1280),(-76,1256))]
        W_=np.array(W_,float);u_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(W_,axis=0),axis=1))];lang=u_[-1];u_/=lang;m2=90;T=np.linspace(0,1,m2);M_=CubicSpline(u_,W_)(T);tg=np.gradient(M_,axis=0);tg/=np.linalg.norm(tg,axis=1)[:,None]
        e1_=np.cross(tg,[0,1,0.3]);e1_/=np.linalg.norm(e1_,axis=1)[:,None];e2_=np.cross(tg,e1_);ende=.90;w=10.5*np.interp(T,[0,.10,.5,ende,ende+.015,.96,1],[.95,1.,.95,.66,.42,.80,.25]);nn=6600;gr=rg.integers(0,3,nn);r_=np.sqrt(rg.random(nn));ph=rg.uniform(0,6.28,nn);ua=(r_*np.cos(ph))[:,None];ub=(r_*np.sin(ph))[:,None]
        th=2*np.pi*T[None]*lang/52+gr[:,None]*2*np.pi/3;fl=np.interp(T,[0,.04,ende-.01,ende+.01],[.3,1,1,0])[None];c1=.62*np.sin(th)*fl;c2=.46*np.sin(2*th)*fl;dk=.50*fl+.95*(1-fl)
        # Haare laufen in jeder Strähne leicht schräg mit
        dr=.9*np.cos(th)*fl;ua2=ua*np.cos(dr)-ub*np.sin(dr);ub2=ua*np.sin(dr)+ub*np.cos(dr);P2=M_[None]+((c1+ua2*dk)*w[None])[...,None]*e1_[None]+((c2+ub2*dk)*w[None])[...,None]*e2_[None]
        P2=P2+rg.normal(0,.25,(nn,1,3))+.5*np.sin(T[None,:,None]*40+rg.uniform(0,6.28,(nn,1,3)))*(1-fl[...,None]*.7);L.append((P2,1.0,'haar'))
        i0=int((ende+.006)*(m2-1));nb_=700;ph=rg.uniform(0,6.28,nb_);dz_=rg.uniform(-2.6,2.6,nb_);q_=np.linspace(0,.9,5);a_=ph[:,None]+q_[None];rb_=5.6;L.append((M_[i0]+rb_*np.cos(a_)[...,None]*e1_[i0]+rb_*np.sin(a_)[...,None]*e2_[i0]+(dz_[:,None]*np.ones((1,5)))[...,None]*tg[i0],1.3,'band'))
    if g=='d':
        # Mischung: Seiten und Nacken kurz, oben lang und über eine Seite gelegt
        az,el=wurzeln(25000,'f');a=np.abs(np.degrees(az));p0=S.P(az,el);lang=(p0[:,0]<np.interp(a,[0,80,130,180],[26,34,70,90]))&(el>np.radians(np.interp(a,[0,50,75,110,150,180],[10,10,30,34,44,46])))
        i=~lang;q0=p0[i];nr=q0-S.C;nr/=np.linalg.norm(nr,axis=1)[:,None];re=(q0[:,0]>0)*sm((el[i]-.05)/.55);lg=15+16*re+rg.normal(0,2,i.sum());rt=np.stack([.25*np.sign(q0[:,0])*re,.75+0*lg,-.55+.25*re],1);d=nr*(.30+.5*re)[:,None]+rt*.6;p=q0;P_=[p]
        for j in range(1,m):
            d=d+rt*.18;d/=np.linalg.norm(d,axis=1)[:,None];p=p+d*(lg/(m-1))[:,None];q=p-S.C;r=np.linalg.norm(q,axis=1);A_,E_=richt(q/r[:,None]);r0=S.R(A_,E_);p=S.C+q/r[:,None]*np.clip(r,r0+1,r0+4+8*re)[:,None];P_.append(p)
        L.append((buschen(np.stack(P_,1),buendel(az[i],el[i],500),.4,.7),1.05,'haar'))
        i=lang;A0,E0=az[i],el[i];k_=i.sum();bg=buendel(A0,E0,170);wl=rg.uniform(0,6.28,k_)[bg][:,None];zi=rg.normal(0,1,k_)[bg]
        ad=np.degrees(A0);z1=-np.where(np.abs(ad)<100,np.interp(ad,[-100,-60,0,60,100],[104,84,66,60,150]),np.where(ad>0,360-ad,np.abs(ad)))+4*zi;ze=np.radians(np.interp(-z1,[58,75,100,130,170,260],[-14,-11,-6,6,8,14])+6*zi+rg.normal(0,2.5,k_));z1=np.radians(z1);tt=t[None]
        d0=((z1-A0+np.pi)%(2*np.pi)-np.pi);d0=np.where((A0>1.75),z1+2*np.pi-A0,d0);A_=A0[:,None]+d0[:,None]*sm(tt*1.35)+.075*np.sin(tt*7+wl)*tt**1.2;E_=E0[:,None]+(ze-E0)[:,None]*tt**1.35+(np.radians(16)*np.clip(np.cos(A0),0,1))[:,None]*np.sin(np.pi*np.clip(tt*1.1,0,1))
        h=2+19*np.sin(np.pi*np.clip(tt*.72+.02,0,1))**.75+rg.uniform(0,5,k_)[:,None]+5*np.sin(tt*8+wl)*tt**1.4;L.append((buschen(S.P(A_,E_,h),bg,.8,1.3),1.1,'haar'))
    return S,L
def brauen(g,K):
    k,f,n=K['kopf'];e=[a.mean(0) for a,_ in K['augen']];L=[];tr=cKDTree(k[:,[0,2]][k[:,1]<np.median(k[:,1])-20]);vk=k[k[:,1]<np.median(k[:,1])-20]
    for c in e:
        s=np.sign(c[0]);nn=900;u=rg.random(nn);dick={'m':2.0,'f':1.35,'d':1.6}[g];x=abs(c[0])-17+u*37;z=c[2]+{'m':14.5,'f':17,'d':15.5}[g]+np.interp(u,[0,.62,1],[0,{'m':3,'f':5,'d':4}[g],-3])+rg.normal(0,1,nn)*dick*np.interp(u,[0,.15,.7,1],[.75,.8,.6,.25]);q=np.linspace(0,1,5);X=s*(x[:,None]+q[None]*8);Z_=z[:,None]+q[None]*np.interp(u,[0,.3,1],[3.4,1.2,-1.2])[:,None]
        d,j=tr.query(np.c_[X.ravel(),Z_.ravel()],k=4);Y=vk[j][:,:,1].mean(1).reshape(X.shape)-1.0;L.append((np.stack([X,Y,Z_],-1),.42,'braue'))
    return L
def baender(L,c,s,g):
    """Strähnen als zur Kamera gedrehte Bänder: Ecken, Tangenten, Flächen, Helligkeit je Haar"""
    V,T,F,B,A=[],[],[],[],[];o=0
    for Pt,br,art in L:
        Pt=dreh(g,Pt);n,m=Pt.shape[:2];X=Pt[...,0]*c+Pt[...,1]*s;Y=-Pt[...,0]*s+Pt[...,1]*c;Q=np.stack([X,Pt[...,2],-Y],-1);tg=np.gradient(Q,axis=1);tg/=np.linalg.norm(tg,axis=2,keepdims=True)+1e-6
        q=np.stack([-tg[...,1],tg[...,0]],-1);q/=np.linalg.norm(q,axis=2,keepdims=True)+1e-6;w=br/2*np.interp(np.linspace(0,1,m),[0,.75,1],[1,1,.35])[None,:,None];a,b=Q.copy(),Q.copy();a[...,:2]-=q*w;b[...,:2]+=q*w
        V.append(np.stack([a,b],2).reshape(-1,3));T.append(np.repeat(tg.reshape(-1,3),2,0));h=np.clip(rg.normal(1,.13,n),.6,1.4);B.append(np.stack([np.repeat(h,2*m),np.tile(np.repeat(np.linspace(0,1,m),2),n),np.full(2*n*m,{'haar':0,'braue':1,'band':2}[art])],1))
        i=(np.arange(n)[:,None]*m+np.arange(m-1)[None]).ravel()*2+o;F.append(np.concatenate([np.stack([i,i+1,i+2],1),np.stack([i+1,i+3,i+2],1)]));o+=2*n*m
    return np.concatenate(V),np.concatenate(T),np.concatenate(B),np.concatenate(F).astype(np.int32)
def frisur(g,K,w,S_,W,H,cx,cz,Zs):
    """-> Maske, Farbe (0..255) des Haars, Tiefe"""
    if 'str' not in K: K['sch'],K['str']=straehnen(g,K);pass
    c,s=np.cos(np.radians(w)),np.sin(np.radians(w));V,T,B,F=baender(K['str'],c,s,g);q=np.ascontiguousarray(np.stack([(V[:,0]-cx)*S_+W/2,(cz-V[:,1])*S_+H/2,V[:,2]],1).astype(np.float32));R=[]
    C=K['sch'].C;Cx=C[0]*c+C[1]*s;Cy=-C[0]*s+C[1]*c;au=np.stack([V[:,0]-Cx,V[:,1]-C[2],V[:,2]+Cy],1);au/=np.linalg.norm(au,axis=1)[:,None]
    for a in(T,B,au):
        Z=Zs.astype(np.float32).copy();I=np.zeros((H,W),np.int32);N=np.zeros((H,W,3),np.float32);a=np.ascontiguousarray(a.astype(np.float32));lib.ras(P(q),P(a),P(F),ctypes.c_long(len(F)),1,W,H,P(Z),P(I),P(N));R.append(N)
    m=I>0;tg=R[0]/(np.linalg.norm(R[0],axis=2,keepdims=True)+1e-6);l=np.array([-.42,.55,.72]);l/=np.linalg.norm(l);hv=l+[0,0,1];hv/=np.linalg.norm(hv)
    df=np.sqrt(np.clip(1-(tg@l)**2,0,1));sp=np.clip(1-(tg@hv)**2,0,1)**22;um=np.clip(.30+.75*np.clip(R[2]@l,-.2,1),.1,1.1);tief=(cz+(H/2-np.arange(H))/S_)[:,None]*np.ones((1,W));um=um+(np.maximum(um,.78)-um)*np.clip((K['top']-172-tief)/40,0,1)
    from karte import fuell
    ao=sum(g_*np.clip((fuell(Z,m|(Zs>-1e8),s_*S_)-Z)/t_,0,1) for s_,t_,g_ in((1.6,4,.5),(5,12,.4),(14,30,.25)));hell=R[1][...,0]*(.72+.34*R[1][...,1])*(.28+.86*df)*um*(1-np.clip(ao,0,.8))
    f=np.array(FARBE[g],float);art=np.round(R[1][...,2]);base=np.where((art==2)[...,None],np.array([52,58,64.]),np.where((art==1)[...,None],f*{'m':.8,'f':.80,'d':.8}[g],f));col=base*1.42*hell[...,None]+(sp*um*(1-np.clip(ao,0,.8))*(art==0)*46)[...,None]*(.4+.6*f/f.max());return m,np.clip(col,0,255),np.where(m,Z,Zs)
def haut_farbe(g,K,w,S_,W,H,cx,cz,Z,I,haut):
    """Grundfarbe je Bildpunkt: Haut, Lippen, Haaransatz, Augen (Iris, Pupille)"""
    c,s=np.cos(np.radians(w)),np.sin(np.radians(w))
    def feld(v,f,a):
        v=dreh(g,v);X=v[:,0]*c+v[:,1]*s;Y=-v[:,0]*s+v[:,1]*c;q=np.ascontiguousarray(np.stack([(X-cx)*S_+W/2,(cz-v[:,2])*S_+H/2,-Y+.02],1).astype(np.float32));Z2=np.where(I>0,Z,-1e9).astype(np.float32).copy();J=np.zeros((H,W),np.int32);N=np.zeros((H,W,3),np.float32);lib.ras(P(q),P(np.ascontiguousarray(a.astype(np.float32))),P(np.ascontiguousarray(f.astype(np.int32))),ctypes.c_long(len(f)),1,W,H,P(Z2),P(J),P(N));return J>0,N
    B=np.ones((H,W,3))*np.array(haut,float);k,f,n=K['kopf'];S=K['sch'];q=k-S.C;az,el=richt(q/np.linalg.norm(q,axis=1)[:,None]);an=np.clip((el-haarlinie(az,'m' if g=='m' else 'f'))/.05+.6,0,1);ohr=(np.abs(k[:,0])>S.br+1.5)&(np.abs(az)>1.1)&(np.abs(az)<2.1);an[ohr]=0
    lm=K['lm'];j,A=feld(k,f,np.stack([LIPPE[g],an,ohr*1.],1));_,Q=feld(k,f,k-S.C);jj=j[...,None];x,xs,z,y=np.abs(Q[...,0]),Q[...,0],Q[...,2]+S.C[2],Q[...,1]+S.C[1];vo=np.clip((-20-Q[...,1])/25,0,1)*j
    mz=lm[[62,66],2].mean();ex=np.abs(lm[36:48,0]).mean();ez=lm[36:48,2].mean();nz=lm[33,2]
    G=lambda a,b,sa,sb:np.exp(-((x-a)/sa)**2-((z-b)/sb)**2)*vo
    # Kieferlinie: darüber deckende Haut
    jx=(np.abs(lm[:9,0])+np.abs(lm[16:7:-1,0]).tolist()+[0])/2 if 0 else (np.abs(lm[0:9,0])+np.abs(lm[16:7:-1,0]))/2;jz=(lm[0:9,2]+lm[16:7:-1,2])/2;o=np.argsort(jx);gr_=np.interp(x,jx[o],jz[o]-3.5);K['gm']=np.maximum(np.clip((z-gr_)/9+.5,0,1),np.clip(A[...,2]*1.5,0,1)*(z>nz-22))*j;K['fein']=vo;lo=(np.abs(lm[31,0])+np.abs(lm[32,0]))/2;K['loch']=np.exp(-((x-lo)/6.8)**4-((z-(lm[31,2]+lm[32,2])/2-2.2)/5.4)**4)*vo;ln=(lm[31,2]+lm[32,2])/2+1.6;K['schl']=np.exp(-((x-lo+.3)/3.1)**2-((z-ln-.6-.22*(x-lo))/1.35)**2)*vo;K['lip']=vo*0
    r1=np.random.default_rng(3);nf=lambda s_:(lambda a:a/a.std())(cv2.GaussianBlur(r1.normal(0,1,(H,W)).astype(np.float32),(0,0),s_*S_));fl=(.6*nf(5)+.4*nf(1.6))[...,None];B=B*(1+jj*np.array([.006,.014,.018])*fl)
    rot=.42*G(ex+12,nz+4,19,14)+.30*G(0,nz+8,11,11)+.42*A[...,2]+.12*G(0,lm[8,2]+10,16,9);rt=np.clip(rot,0,1)[...,None]*{'m':.8,'f':1.,'d':.9}[g];B=B*(1-rt*np.array([.02,.19,.20]))
    ho=(.55*G(ex-2,ez+7,17,6)+.30*G(ex-6,ez-10,14,5))[...,None];B=B*(1-ho*np.array([.13,.18,.17]))
    if g!='f':   # kurzer Bart (Mann), Divers nur ein Hauch
        kie=np.interp(x,[0,18,30,46,58,68,80],[mz-9,mz-8,mz-2,mz+4,mz+14,mz+32,mz+52]);ba=np.clip((kie-z)/7,0,1)*np.clip((z-gr_+16)/16,0,1)*np.clip((8-Q[...,1])/16,0,1)
        sb=np.exp(-(np.clip(np.abs(z-(mz+12.5-.012*x*x))-2.2,0,9)/3.2)**2)*np.clip((34-x)/12,0,1)*np.clip(.55+x/9,0,1)*vo;ub=np.clip((8-x)/4,0,1)*np.clip((mz-9-z)/3,0,1)*np.clip((z-(mz-24))/5,0,1)*vo;ba=np.clip(np.maximum(ba,np.maximum(.9*sb,.8*ub)),0,1)*(1-np.clip(A[...,0]*1.4,0,1))
        fe=np.clip(1+.16*nf(.22)+.10*nf(1.2),.5,1.5);ba=(ba*fe)[...,None]*jj*{'m':.50,'d':.0}[g];ba=np.clip(ba,0,.85);B=B*(1-ba)+np.array(FARBE[g],float)*1.12*ba
    l=np.clip(A[...,0],0,1)[...,None]*jj*{'m':.50,'f':.72,'d':.58}[g];B=B*(1-l)+np.array({'m':(176,112,98),'f':(188,98,92),'d':(180,106,94)}[g],float)*l
    t=np.clip(A[...,1],0,1)[...,None]*jj*(.85-(.55*np.exp(-(x/1.7)**2)*(z>ez+40)*(Q[...,1]<-40))[...,None]*(g=='f'));B=B*(1-t)+np.array(FARBE[g])*.8*t
    # Augenbrauen entlang der Landmarken
    bx=(np.abs(lm[17:22,0])+np.abs(lm[26:21:-1,0]))/2;bz=(lm[17:22,2]+lm[26:21:-1,2])/2;o=np.argsort(bx);bx,bz=bx[o],bz[o];dk,ab=dict(m=(3.5,2.6),f=(2.35,1.8),d=(2.9,2.2))[g]
    mitte=np.interp(x,np.linspace(bx[0]-3,bx[-1]+2,40),CubicSpline(bx,bz)(np.linspace(bx[0],bx[-1],40)))-ab;u=np.clip((x-bx[0]+2)/(bx[-1]-bx[0]+3),0,1);hb=dk*np.interp(u,[0,.14,.5,1],[.72,1.,.85,.2]);ran=np.clip((x-(bx[0]-4))/6,0,1)*np.clip((bx[-1]+2.5-x)/3,0,1)
    br=np.clip((hb-np.abs(z-mitte))/1.2+.35,0,1)*ran*(vo>.05);K['zug']=np.clip(np.maximum(br*1.0,np.clip(A[...,0],0,1)*.2),0,1);br=(br*np.clip(.95+.05*nf(.3),.7,1.1))[...,None]*{'m':.88,'f':.82,'d':.86}[g];B=B*(1-br)+np.array({'m':(50,38,31),'f':(96,68,46),'d':(66,45,35)}[g],float)*br
    for (v,ff),(m0,r) in zip(K['augen'],K['kug']):
        j,A=feld(v,ff,(v-m0)/r);j&=(I>1)&(I<4);ob=cv2.GaussianBlur(cv2.warpAffine((~j).astype(np.float32),np.float32([[1,0,0],[0,1,2.2*S_]]),(W,H)),(0,0),1.0*S_)
        zv=np.array([-np.sin(np.radians(HALT[g][0]))*.75,.0]);ax_,az_=A[...,0]-zv[0]*0,A[...,2]+.02;rad=np.hypot(ax_,az_)+9*(A[...,1]>=0);R_=.50;iris=np.array({'m':(96,126,146),'f':(98,128,100),'d':(122,90,58)}[g],float)
        e=np.clip((R_-rad)*r*S_/1.3+.5,0,1)[...,None];pu=np.clip((.19-rad)*r*S_/1.2+.5,0,1)[...,None];rand=np.clip((rad-.34)/.16,0,1)[...,None];wk=np.arctan2(az_,ax_);fas=(.5+.5*np.sin(wk*23+3*np.sin(wk*7)))[...,None]
        au=np.array([232,224,216.])*(1-np.clip((rad-.6)/.5,0,1)[...,None]*np.array([.10,.19,.20]))*(1-e)+iris*(1+.22*fas*(1-rand))*(1-.62*rand)*e;au=au*(1-pu)+np.array([14,12,12.])*pu;au=au*(1-.62*np.clip(ob,0,1)[...,None])
        gl=np.clip((.075-np.hypot(A[...,0]*c+.17,az_-.20))*r*S_+.5,0,1)[...,None]*(A[...,1]<0)[...,None];au=au*(1-gl)+300*gl;B=np.where(j[...,None],au,B)
        jf=j.astype(np.float32);hoch=lambda d_:cv2.warpAffine(jf,np.float32([[1,0,0],[0,1,-d_*S_]]),(W,H));ob_=hoch({'m':1.2,'f':2.0,'d':1.5}[g]);un_=hoch(-.8);li=cv2.GaussianBlur(np.clip(ob_-jf,0,1),(0,0),.4*S_)*{'m':.82,'f':.96,'d':.9}[g];lu=cv2.GaussianBlur(np.clip(un_-jf,0,1),(0,0),.4*S_)*{'m':.35,'f':.45,'d':.4}[g];li=np.clip(np.maximum(li,lu),0,1)[...,None];B=np.where(j[...,None],B,B*(1-li)+np.array([38,28,25.])*li)
    return B
