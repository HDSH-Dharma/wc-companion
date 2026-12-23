# Hitung ulang jawaban AI dari uji 3 dengan kunci yang stabil di semua rekaman
# Bagian "ketat" di sini memakai ukuran lama yang ternyata salah; lihat koreksi di laporan/uji-4.md
import json,math
from collections import Counter,defaultdict
U3,U4='data/uji3/','data/uji4/'; BATAS=(55,75); BUANG={'t423956','t423964'}
G=defaultdict(list)
for r in map(json.loads,open(U4+'ukuran.jsonl')):
    if 'galat' not in r: G[r['visit']].append(r)
def putusan(ruang,batas,arti):
    nilai={r[arti]>=batas for r in G[ruang]}
    if len(G[ruang])<2 or len(nilai)>1: return 'tidak pasti'
    return 'cukup' if nilai=={True} else 'tidak'
def batas_atas(x,n,z=1.96):
    p=x/n; return round(100*(p+z*z/2/n+z*math.sqrt(p*(1-p)/n+z*z/4/n/n))/(1+z*z/n))
def jawaban(model,ulangan):
    Q=json.load(open(U3+'peta_ai.json')); return {Q[k]:v for k,v in json.load(open(U3+f'ai_{model}.json')).items() if k.startswith(ulangan)}
def lapor(model,ulangan,arti,ruang):
    A=jawaban(model,ulangan); c=Counter((putusan(t,b,arti),A[t][f'n{b}']) for t in ruang for b in BATAS)
    n=lambda k:sum(v for (a,_),v in c.items() if a==k); salah=c['tidak','fit']; benar=c['tidak','no']+c['cukup','fit']; yakin=benar+salah+c['cukup','no']
    print(f"  {model} {ulangan}: salah cukup {salah}/{n('tidak')} (atas {batas_atas(salah,n('tidak'))}%) | kenali {c['cukup','fit']}/{n('cukup')} | yakin benar {benar}/{yakin} | kunci tidak pasti {n('tidak pasti')}")
def tengah(L): L=sorted(L); h=len(L)//2; return L[h] if len(L)%2 else (L[h-1]+L[h])/2
if __name__=='__main__':
    ruang=[t for t in sorted(json.load(open(U3+'kunci_ai.json'))) if t not in BUANG]; print('kamar mandi',len(G),'| di sampel uji 3 tanpa kembar',len(ruang))
    for arti in('longgar','ketat'):
        print(f"\narti {arti}:",', '.join(f"{100*sum(tengah([r[arti] for r in v])>=b for v in G.values())/len(G):.0f}% punya {b} cm" for b in BATAS))
        for m in('opus','sonnet'):
            for u in('r1','r2'): lapor(m,u,arti,ruang)
