import json,math,sys,numpy as np
from collections import Counter,defaultdict
U='data/uji3/'; K={t:k['cm'] for t,k in json.load(open(U+'kunci_ai.json')).items()}; Q=json.load(open(U+'peta_ai.json')); CAP=100
def wil(x,n,z=1.96): p=x/n; a=(p+z*z/2/n)/(1+z*z/n); b=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return round(100*max(0,a-b)),round(100*min(1,a+b))
def tanda(d,n=20000):
    r=np.random.default_rng(1); s=r.choice([-1,1],(n,len(d))); return float((np.abs((s*d).mean(1))>=abs(d.mean())-1e-12).mean())
def lapor(m,r):
    A={Q[k]:v for k,v in json.load(open(U+f'ai_{m}.json')).items() if k.startswith(f'r{r}')}; T=sorted(A)
    if len(T)<len(K): print(m,r,'belum lengkap',len(T)); return
    y=np.array([min(K[t],CAP) for t in T]); x=np.array([min(A[t]['side_cm'],CAP) for t in T]); e=abs(x-y); md=np.median(y); b1=abs(md-y); b2=abs(45-y); I=[(A[t][q],K[t]>=s,K[t]-s) for t in T for q,s in(('n55',55),('n75',75))]
    no=[a for a,g,_ in I if not g]; ya=[a for a,g,_ in I if g]; yk=[(a=='fit')==g for a,g,_ in I if a!='unsure']; ragu=1-len(yk)/len(I); sm=no.count('fit')
    print(f"\n{m} ulangan {r}: galat {e.mean():.0f} (tengah {np.median(e):.0f}) | nilai tengah {b1.mean():.0f} p={tanda(b1-e):.4f} | 45 cm {b2.mean():.0f} p={tanda(b2-e):.4f} | arah {(x-y).mean():+.0f} | korelasi {np.corrcoef(x,y)[0,1]:.2f}")
    print(f"  salah cukup {sm}/{len(no)} {wil(sm,len(no))}% | kenali {ya.count('fit')}/{len(ya)} | yakin benar {sum(yk)}/{len(yk)} {wil(sum(yk),len(yk))}% | ragu {len(I)-len(yk)}/{len(I)}")
    d=[i for i in I if abs(i[2])<=10]; j=[i for i in I if abs(i[2])>10]
    for n,L in(('dekat batas (<=10 cm)',d),('jauh',j)): print('  ',n,'tidak cukup',Counter(a for a,g,_ in L if not g),'cukup',Counter(a for a,g,_ in L if g))
    km={t for t in T if K[t]<75}; ks=sum(any(A[t][q]=='fit' and K[t]<s for q,s in(('n55',55),('n75',75))) for t in km); print('   per kamar mandi salah cukup',ks,'/',len(km),wil(ks,len(km)))
    C=[(b1-e).mean()>0 and tanda(b1-e)<.05 and (b2-e).mean()>0 and tanda(b2-e)<.05,sm/len(no)<=.10,sum(yk)/len(yk)>=.85 and ragu<=.40,ya.count('fit')/len(ya)>=.5]; print('   SYARAT',C,'LOLOS' if all(C) else 'TIDAK LOLOS')
    return A
if __name__=='__main__':
    for m in sys.argv[1:]:
        R=[a for a in(lapor(m,r) for r in(1,2,3)) if a]
        if len(R)>1: n=sum(len({a[t][q] for a in R})==1 for t in K for q in('n55','n75')); print('  sama di semua ulangan',n,'/',2*len(K),'| selisih cm antar ulangan tengah',np.median([max(a[t]['side_cm'] for a in R)-min(a[t]['side_cm'] for a in R) for t in K]))
