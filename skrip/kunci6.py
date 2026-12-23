# Kunci ketat yang dibetulkan. Area di samping dudukan: dari 40 cm di belakang ujung kloset sampai 30 cm di depannya.
# "cukup"/"tidak" hanya kalau tetap sama saat batas belakangnya digeser ke 30 cm; selain itu "ragu". Lantai harus terekam >=70%.
import numpy as np,json,glob
from collections import defaultdict,Counter
U='data/uji5/'; TEPI=.08; DEPAN=.30
def jarak(m,n,h,L,W,g,mulai):
    k=(h>.1)&(h<1); u=(g*n-W/2)[k]; x=(m-L/2)[k]; J=[]
    for a in np.arange(-mulai,DEPAN-.001,.05):
        q=np.sort(u[(x>=a)&(x<a+.05)&(u>TEPI)]); J.append(float(q[4]) if len(q)>=5 else 9.)
    return min(J)
def lantai(m,n,h,L,W,g,mulai,lb):
    x=m-L/2; u=g*n-W/2; q=(abs(h)<.10)&(x>=-mulai)&(x<DEPAN)&(u>0)&(u<lb); H,_,_=np.histogram2d(x[q],u[q],bins=[np.arange(-mulai,DEPAN+.001,.1),np.arange(0,lb+.001,.1)]); return float((H>=2).mean())
def ukur(f):
    z=np.load(f); m,n,h=z['t'].T/1000; L,W,_=z['lw']; return str(z['visit']),dict(id=f.split('/')[-1][:-4],sisi=[dict(g=g,d40=jarak(m,n,h,L,W,g,.4),d30=jarak(m,n,h,L,W,g,.3),l60=lantai(m,n,h,L,W,g,.4,.6),l75=lantai(m,n,h,L,W,g,.4,.7)) for g in(1,-1)])
def rekaman(r,b):
    S=[]
    for s in r['sisi']: S.append('tidak' if s['d30']<b else 'ragu' if s['d40']<b else 'cukup' if s['l60' if b<.7 else 'l75']>=.7 else 'buta')
    return 'cukup' if 'cukup' in S else 'ragu' if 'ragu' in S else 'buta' if 'buta' in S else 'tidak'
def ruang(R,b):
    s=[x for x in(rekaman(r,b) for r in R) if x!='buta']; return ('tidak terekam' if not s else 'ragu' if len(set(s))>1 or s[0]=='ragu' else s[0]),len(s)
if __name__=='__main__':
    G=defaultdict(list)
    for f in glob.glob(U+'titik/*.npz'): v,r=ukur(f); G[v].append(r)
    json.dump(G,open(U+'kunci6.json','w')); print('kamar mandi',len(G),'rekaman',sum(map(len,G.values())))
    for b in(.55,.60,.75):
        c=Counter(ruang(R,b)[0] for R in G.values()); d=sum(c.values())-c['tidak terekam']; print(f"{b*100:.0f} cm:",dict(c),f"| cukup {100*c['cukup']/d:.0f}% sampai {100*(c['cukup']+c['ragu'])/d:.0f}% dari {d}")
    print('stabil 60 (>=2 rekaman):',Counter(ruang(R,.6)[0] for R in G.values() if ruang(R,.6)[1]>=2))
