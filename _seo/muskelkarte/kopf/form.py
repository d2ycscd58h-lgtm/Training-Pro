"""Gesichtsform aus Messwerten: kleinste Abweichung vom Durchschnitt der Scans, die die Maße erfüllt"""
import sys;sys.path.insert(0,'/home/claude/work/kopf2')
from lade import *
LM=[1225,1888,1052,367,1719,1722,2199,1447,966,3661,4390,3927,3924,2608,3272,4088,3443,268,493,1914,2044,1401,3615,4240,4114,2734,2509,978,4527,4942,4857,1140,2075,1147,4269,3360,1507,1542,1537,1528,1518,1511,3742,3751,3756,3721,3725,3732,5708,5695,2081,0,4275,6200,6213,6346,6461,5518,5957,5841,5702,5711,5533,6216,6207,6470,5517,5966]
L0=N[LM];LI=I[:,LM]
def d(a,b,k): return ({(a,k):1.,(b,k):-1.})
def mit(*q):
    o={}
    for f,D_ in q:
        for k,w in D_.items(): o[k]=o.get(k,0)+f*w
    return o
M={'gesicht_b':d(15,1,0),'kiefer_b':d(12,4,0),'kinn_b':d(10,6,0),'innenauge':d(42,39,0),'aussenauge':d(45,36,0),'nase_b':d(35,31,0),'mund_b':d(54,48,0),
 'hoehe':d(27,8,1),'nase_h':d(27,33,1),'untergesicht':d(33,8,1),'oberlippe':d(51,62,1),'unterlippe':d(66,57,1),'auge_auf':mit((.25,d(37,41,1)),(.25,d(38,40,1)),(.25,d(43,47,1)),(.25,d(44,46,1))),
 'wurzel_t':mit((1,d(27,39,2)),),'nase_t':d(30,33,2),'spitze_h':d(30,33,1),'loch_b':d(34,32,0),'braue_t':mit((.5,d(19,37,2)),(.5,d(24,44,2))),'kinn_t':d(8,57,2),'braue_h':mit((.5,d(19,37,1)),(.5,d(24,44,1))),'mundwinkel':mit((.5,d(48,62,1)),(.5,d(54,62,1))),'augenwinkel':mit((.5,d(36,39,1)),(.5,d(45,42,1)))}
def wert(X,m): return 10*sum(w*X[...,i,k] for (i,k),w in M[m].items())
def loese(ziel,lam=.02,zus={}):
    n=list(ziel);A=np.stack([wert(LI,m) for m in n]);b=np.array([ziel[m][0]-wert(L0,m) for m in n]);w=np.array([ziel[m][1] for m in n]);A_=A*w[:,None];c=np.linalg.solve(A_.T@A_+lam*np.eye(100),A_.T@(b*w));return c
if __name__=='__main__':
    for m in M: print(f'{m:14s} Mittel {wert(L0,m):7.1f}  Streuung {np.sqrt((wert(LI,m)**2).sum()):5.1f}')
