# pakai: skor_teman5.py < jawaban.txt ; satu kode per orang: WC2|kode|Y/T|detik|43 huruf c/t/r
import json,os,re,sys,numpy as np
U='data/uji5/'
if not os.path.exists(U+'peta_teman.json'): sys.exit('peta_teman.json belum dibuka, karena teman yang mengisi bisa melihat kuncinya. Menyusul setelah semua jawaban masuk.')
P=json.load(open(U+'peta_teman.json')); K=json.load(open(U+'kunci_ai.json')); E=json.load(open(U+'mudah.json')); Q=json.load(open(U+'peta_ai.json')); I=[i for i in sorted(P) if P[i] in K]; KACA=[i for i in sorted(P) if P[i] not in K]
cukup={i:K[P[i]]=='cukup' for i in I}; benar=lambda j,i:j[i]!='r' and (j[i]=='c')==cukup[i]
def nilai(j): return sum(benar(j,i) for i in I),sum(j[i]=='c' and not cukup[i] for i in I)
def buang(j,d):
    if d<80: return 'terlalu cepat'
    if sum(j[i]=='r' for i in I)>len(I)/2: return 'kebanyakan ragu'
    for k in('sempit','cukup'):
        L=[i for i in I if P[i] in E[k]]
        if sum(benar(j,i) for i in L)<.6*len(L): return f'salah di foto mudah ({k})'
def ai(m,r):
    A={Q[k]:v['answer'] for k,v in json.load(open(U+f'ai_{m}.json')).items() if k.startswith(r)}; return {i:{'fit':'c','no':'t','unsure':'r'}[A[P[i]]] for i in I}
if __name__=='__main__':
    O={k:(dict(zip(sorted(P),s)),y,int(d)) for k,y,d,s in re.findall(r'WC2\|(\w+)\|([YT])\|(\d+)\|([ctr]{43})',sys.stdin.read())}
    for m in('opus','sonnet'):
        for r in('r1','r2'): print('AI',m,r,'benar %d/41, salah cukup %d/25'%nilai(ai(m,r)))
    N=[];pakai=[]
    for k,(j,y,d) in O.items():
        n=nilai(j); b=buang(j,d); print('orang',k,'(pernah membantu)' if y=='Y' else '',f'{d//60} menit {d%60} detik: benar {n[0]}/41, salah cukup {n[1]}/25, kaca dibilang cukup {sum(j[i]=="c" for i in KACA)}/2',f'-- DIBUANG: {b}' if b else '')
        if not b: N.append(n); pakai.append(j)
    if not N: sys.exit('PUTUSAN: belum ada jawaban yang bisa dipakai')
    o=ai('opus','r1'); bo,so=nilai(o); med=np.median(np.array(N),0); d=np.array([benar(o,i)-np.mean([benar(j,i) for j in pakai]) for i in I]); g=np.random.default_rng(1); p=float((np.abs((g.choice([-1,1],(20000,len(d)))*d).mean(1))>=abs(d.mean())-1e-12).mean())
    print(f'\norang dipakai {len(N)} dari {len(O)} | tengah: benar {med[0]:.0f}, salah cukup {med[1]:.0f} | Opus: benar {bo}, salah cukup {so} | selisih {d.mean():+.2f} per foto, p={p:.3f}')
    print('PUTUSAN:','belum cukup orang (minimal 10)' if len(N)<10 else 'GUGUR' if med[0]>=bo and med[1]<=2 else 'LANJUT' if d.mean()>0 and p<.05 and so<=med[1] else 'BELUM JELAS')
