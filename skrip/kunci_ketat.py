# Uji kepekaan SETELAH hasil dilihat: 32 kamar mandi foto jelas diukur ulang dengan aturan yang lebih ketat
import sys,json,os,math; sys.path.insert(0,'skrip')
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from pilih_foto2 import get,B,T,P
from ukur_ruang import baca,TEPI
U='data/uji2/'
ATUR={'dipakai (mulai 20 cm)':(.20,25,.10),'mulai 10 cm':(.10,25,.10),'mulai 5 cm':(.05,25,.10),'mulai 5 cm, 10 titik':(.05,10,.10)}
def luas(V,b,mulai,n,zm):
    x,y,z,a,sx,sy,sz=b; ex=np.array([math.cos(a),math.sin(a)]); ey=np.array([-math.sin(a),math.cos(a)])
    maju,samp,L,W=(ex,ey,sx,sy) if sx>=sy else (ey,ex,sy,sx); d=V[:,:2]-[x,y]; m=d@maju; s=d@samp; h=V[:,2]-(z-sz/2); k=(h>zm)&(h<1.0)
    dk=lambda u:int((k&(abs(s)<W/2*.9)&(u>L/2-.12)&(u<L/2+.12)).sum()); f=m if dk(m)<dk(-m) else -m
    def q(u):
        t=np.sort(u[k&(f>-L/2+mulai)&(f<L/2)&(u>W/2+TEPI)]); return float(t[n-1]-W/2) if len(t)>=n else None
    v=[w for w in(q(s),q(-s)) if w is not None]; return max(v)*100 if len(v)==2 else None
def satu(h):
    i=h['id']; f=P+f'tmp/k{i}.ply'; open(f,'wb').write(get(f'{B}/{i}/{i}_3dod_mesh.ply')); V=baca(f); os.remove(f)
    return h['tempat'],{n:luas(V,T[i][0],*r) for n,r in ATUR.items()}
if __name__=='__main__':
    K=json.load(open(U+'kunci.json')); H={h['tempat']:h for h in json.load(open(U+'pilihan_final.json'))}; J={k['tempat']:n for n,k in K.items() if k['mode']=='jelas'}
    with ProcessPoolExecutor(4) as ex: R=dict(ex.map(satu,[H[t] for t in J]))
    json.dump(R,open(U+'kunci_ketat.json','w'),indent=0); A={m:json.load(open(U+f'jawab_{m}.json')) for m in('opus','sonnet')}
    for a in ATUR:
        print('\n'+a)
        for m in A:
            L=[(A[m][n][q],R[t][a] is not None and R[t][a]>=s) for t,n in J.items() for q,s in(('n55',55),('n100',100))]; tm=[v for v,g in L if not g]; mu=[v for v,g in L if g]; y=[(v=='fit')==g for v,g in L if v!='unsure']
            e=[abs(A[m][n]['side_cm']-R[t][a]) for t,n in J.items() if R[t][a] is not None]
            print(f"  {m}: salah bilang muat {tm.count('fit')}/{len(tm)} | muat dikenali {mu.count('fit')}/{len(mu)} | benar saat yakin {sum(y)}/{len(y)} | galat rata-rata {np.mean(e):.0f} tengah {np.median(e):.0f}")
    b='mulai 5 cm'; print('\nberubah >15 cm:',[(J[t],t,round(K[J[t]]['samping']),[None if r[a] is None else round(r[a]) for a in ATUR],A['opus'][J[t]]['side_cm']) for t,r in R.items() if any(v is None or abs(v-K[J[t]]['samping'])>15 for v in r.values())])
