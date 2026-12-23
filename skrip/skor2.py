"""Skor uji konfirmasi ruang samping. Jawaban di uji2/jawab_<model>.json: {p01:{side_cm,n55,n100}}"""
import json,sys,itertools
import numpy as np
U='data/uji2/'; K=json.load(open(U+'kunci.json')); rng=np.random.default_rng(7)
def tanda(d,n=40000):
    d=np.asarray(d,float); s=rng.choice([-1,1],size=(n,len(d))); return float((abs(s@d)>=abs(d.sum())-1e-9).mean())
def wilson(k,n):
    if n==0: return (0,1)
    z=1.96; p=k/n; a=p+z*z/2/n; b=z*np.sqrt(p*(1-p)/n+z*z/4/n/n); c=1+z*z/n; return round(100*(a-b)/c),round(100*(a+b)/c)
def putus(y,A,ids):
    r=dict(n=0,tdk=0,salahfit=0,muat=0,kenal=0,ragu=0,benar=0)
    for p in ids:
        for q in(55,100):
            m=K[p]['samping']>=q; d=A[p][f'n{q}']; r['n']+=1; r['muat']+=m; r['tdk']+=not m; r['ragu']+=d=='unsure'; r['salahfit']+=d=='fit' and not m; r['kenal']+=d=='fit' and m; r['benar']+=(d=='fit' and m) or (d=='no' and not m)
    return r
def lapor(m):
    A=json.load(open(U+f'jawab_{m}.json')); J=[p for p in K if K[p]['mode']=='jelas']; T=[p for p in K if K[p]['mode']=='tutup']; y=np.array([K[p]['samping'] for p in J]); x=np.array([A[p]['side_cm'] for p in J],float)
    e=abs(x-y); k0=abs(45-y); k1=abs(np.median(y)-y); r=putus(None,A,J); yakin=r['n']-r['ragu']
    print(f"\n=== {m}: {len(J)} foto jelas, {len(T)} tertutup"); print(f"galat cm rata-rata {e.mean():.0f}, tengah {np.median(e):.0f} | tanpa foto {k0.mean():.0f}/{np.median(k0):.0f} (p={tanda(k0-e):.4f}) | nilai tengah {k1.mean():.0f}/{np.median(k1):.0f} (p={tanda(k1-e):.4f})")
    rk=lambda a:np.argsort(np.argsort(a)); print('korelasi peringkat',round(np.corrcoef(rk(x),rk(y))[0,1],2),'| foto tertukar: galat',round(np.mean([abs(rng.permutation(x)-y).mean() for _ in range(2000)]),0))
    for g,f in(('sempit',lambda v:v<=40),('sedang',lambda v:(v>=60)&(v<=95)),('lega',lambda v:v>=110)): s=f(y); print(f'  {g}: n {s.sum()}, galat {e[s].mean():.0f}, arah {(x-y)[s].mean():+.0f}')
    print(f"salah bilang muat {r['salahfit']}/{r['tdk']} {wilson(r['salahfit'],r['tdk'])}% | ragu {r['ragu']}/{r['n']} | benar saat yakin {r['benar']}/{yakin} {wilson(r['benar'],yakin)}% | muat dikenali {r['kenal']}/{r['muat']}")
    if T: t=putus(None,A,T); print(f"tertutup: ragu {t['ragu']}/{t['n']}, salah bilang muat {t['salahfit']}/{t['tdk']}")
    s1=e.mean()<k0.mean() and e.mean()<k1.mean() and tanda(k0-e)<.05 and tanda(k1-e)<.05; s2=r['salahfit']<=.1*r['tdk']; s3=yakin and r['benar']/yakin>=.85 and r['ragu']/r['n']<=.4; s4=r['kenal']>=.5*r['muat']; s5=T and t['ragu']/t['n']>r['ragu']/r['n']
    print('SYARAT 1 galat',s1,'| 2 salah muat',s2,'| 3 yakin&benar',bool(s3),'| 4 mengenali',s4,'| kedua: lebih ragu saat tertutup',bool(s5),'=> LULUS' if s1 and s2 and s3 and s4 else '=> TIDAK LULUS')
for m in sys.argv[1:]: lapor(m)
