# pakai: skor_teman.py < jawaban.txt  (satu kode per baris: WC1|kode|Y/T|detik|56 huruf c/t/r)
import os,sys,re,json,numpy as np
from collections import defaultdict
U4='data/uji4/'
if not os.path.exists(U4+'peta_teman.json'): sys.exit('peta_teman.json belum dibuka, karena teman yang mengisi bisa melihat kuncinya. Menyusul setelah semua jawaban masuk.')
U3='data/uji3/'; P=json.load(open(U4+'peta_teman.json')); G=defaultdict(list)
for r in map(json.loads,open(U4+'ukuran.jsonl')):
    if 'galat' not in r: G[r['visit']].append(r['longgar'])
I=sorted(P); kunci={(i,b):all(x>=b for x in G[P[i]]) for i in I for b in(55,75)}; urut=[(i,b) for i in I for b in(55,75)]
mudah=[(i,b) for i,b in urut if all(x<35 for x in G[P[i]]) or all(x>110 for x in G[P[i]])]
def buang(j,d):
    if d<90: return 'terlalu cepat'
    if sum(v=='r' for v in j.values())>28: return 'kebanyakan ragu'
    if sum(j[k]!='r' and (j[k]=='c')==kunci[k] for k in mudah)<.6*len(mudah): return 'salah di foto mudah'
def nilai(j): return sum(j[k]!='r' and (j[k]=='c')==kunci[k] for k in urut),sum(j[k]=='c' and not kunci[k] for k in urut)
def per_ruang(j): return np.array([sum(j[i,b]!='r' and (j[i,b]=='c')==kunci[i,b] for b in(55,75)) for i in I],float)
def ai(m,r):
    Q=json.load(open(U3+'peta_ai.json')); A={Q[k]:v for k,v in json.load(open(U3+f'ai_{m}.json')).items() if k.startswith(r)}; h={'fit':'c','no':'t','unsure':'r'}; return {(i,b):h[A[P[i]][f'n{b}']] for i,b in urut}
if __name__=='__main__':
    O={}
    for b in sys.stdin:
        for k,y,d,s in re.findall(r'WC1\|(\w+)\|([YT])\|(\d+)\|([ctr]{56})',b): O[k]=(dict(zip(urut,s)),y,int(d))
    print('kunci: tidak cukup',sum(not v for v in kunci.values()),'cukup',sum(kunci.values()))
    for m in('opus','sonnet'):
        for r in('r1','r2'): print('AI',m,r,'benar %d/56, salah cukup %d'%nilai(ai(m,r)))
    if not O: sys.exit()
    print('foto mudah:',len(mudah)//2); N=[]; pakai={}
    for k,(j,y,d) in O.items(): n=nilai(j); alasan=buang(j,d); print('  DIBUANG:',alasan) if alasan else (N.append(n),pakai.update({k:j})); print('orang',k,'pernah membantu' if y=='Y' else '',f'{d//60} menit','benar %d/56, salah cukup %d, ragu %d'%(*n,sum(v=='r' for v in j.values())))
    if not N: sys.exit('PUTUSAN: belum ada jawaban yang bisa dipakai')
    N=np.array(N); o=ai('opus','r1'); bo,so=nilai(o); med=np.median(N,0); d=per_ruang(o)-np.mean([per_ruang(j) for j in pakai.values()],0); g=np.random.default_rng(1); p=float((np.abs((g.choice([-1,1],(20000,len(d)))*d).mean(1))>=abs(d.mean())-1e-12).mean())
    print(f'\norang {len(N)} | tengah: benar {med[0]:.0f}, salah cukup {med[1]:.0f} | Opus: benar {bo}, salah cukup {so} | selisih per ruangan {d.mean():+.2f}, p={p:.3f}')
    print('PUTUSAN:','belum cukup orang (minimal 10)' if len(N)<10 else 'GUGUR' if med[0]>=bo and med[1]<=3 else 'LANJUT' if d.mean()>0 and p<.05 and so<=med[1] else 'BELUM JELAS')
