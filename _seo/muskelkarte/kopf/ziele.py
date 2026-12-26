from form import *
Z_={'m':dict(gesicht_b=(143,1),kiefer_b=(116,1),kinn_b=(62,1),innenauge=(33.5,2),aussenauge=(89.5,1.5),nase_b=(24.5,2),mund_b=(53,1.5),hoehe=(120,1),nase_h=(53,1.5),untergesicht=(67.5,1),oberlippe=(7.0,2),unterlippe=(9.0,2),auge_auf=(8.8,3),wurzel_t=(21,1.2),nase_t=(16.5,1),braue_t=(8.5,1.5),braue_h=(21,2),kinn_t=(-7,1),mundwinkel=(-.8,2),augenwinkel=(2.0,2)),
 'f':dict(gesicht_b=(134,1),kiefer_b=(102,1),kinn_b=(52,1),innenauge=(32.5,2),aussenauge=(88.5,1.5),nase_b=(21.5,2),mund_b=(49.5,1.5),hoehe=(110.5,1),nase_h=(48.5,1.5),untergesicht=(60.5,1),oberlippe=(9.6,2),unterlippe=(11.4,2),auge_auf=(10.2,3),wurzel_t=(18,1.2),nase_t=(15.5,1),braue_t=(4.5,1.5),braue_h=(25,2),kinn_t=(-10,1),mundwinkel=(-.6,2),augenwinkel=(3.2,2))}
Z_['d']={k:((Z_['m'][k][0]+Z_['f'][k][0])/2,Z_['m'][k][1]) for k in Z_['m']}
AUS={'m':{'eyeBlink_L':.13,'eyeBlink_R':.13,'eyeSquint_L':.25,'eyeSquint_R':.25,'mouthSmile_L':.10,'mouthSmile_R':.14},'f':{'eyeBlink_L':.10,'eyeBlink_R':.10,'eyeSquint_L':.15,'eyeSquint_R':.15,'mouthSmile_L':.16,'mouthSmile_R':.13},'d':{'eyeBlink_L':.12,'eyeBlink_R':.12,'eyeSquint_L':.2,'eyeSquint_R':.2,'mouthSmile_L':.14,'mouthSmile_R':.10}}
def netz_(g,lam=1.2,aus=None):
    c=loese(Z_[g],lam);X=N+np.tensordot(c,I,1)
    for n,w in (AUS[g] if aus is None else aus).items(): X=X+w*E[n]
    # Nasenspitze und Nasenflügel etwas tiefer, Nasenlöcher enger: von vorn kaum sichtbar
    l=X[LM].copy();w=lambda p,q:np.exp(-(((X-p)/np.array(q))**2).sum(1))*(np.arange(len(X))<11248)
    t=w(l[30]+[0,-.15,0],(1.0,.62,1.3));fl=w(l[31]+[-.25,.15,0],(.55,.55,1.1))+w(l[35]+[.25,.15,0],(.55,.55,1.1));X=X.copy();X[:,1]-=.36*t+.10*fl
    for a,b in((31,32),(35,34)):
        m_=(l[a]+l[b])/2;q=w(m_,(.55,.42,.9));X[:,0]+=(m_[0]-X[:,0])*.55*q;X[:,1]+=(m_[1]+.05-X[:,1])*.62*q
    return X,c
if __name__=='__main__':
    from seh import *
    R=[]
    for lam in(.6,2.,6.):
        r=[]
        for g in 'mfd':
            X,c=netz_(g,lam);print(g,lam,'Abstand vom Mittel',np.sqrt((c**2).mean()).round(2),np.abs(c).max().round(1));r+=[bild(X,w,S=2) if 0 else bild(X,w) for w in(0,35)]
        R.append(r)
    zeig(R,'/tmp/shots/ziel.png',.85)
