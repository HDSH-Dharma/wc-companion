import json
from collections import defaultdict,Counter
LB=(55,60,75); G=defaultdict(list)
for r in map(json.loads,open('data/uji5/ukuran.jsonl')):
    if 'galat' not in r: G[r['visit']].append(r)
def rek(r,b,arti):
    s=[('tidak' if x[arti]<b else 'cukup' if x['lantai_'+arti][LB.index(b)]>=.7 else 'buta') for x in r['sisi']]
    return 'cukup' if 'cukup' in s else 'buta' if 'buta' in s else 'tidak'
def ruang(v,b,arti):
    s=[x for x in(rek(r,b,arti) for r in G[v]) if x!='buta']; return 'tidak terekam' if not s else s[0] if len(set(s))==1 else 'berubah-ubah'
def stabil(v,b,arti): s=[x for x in(rek(r,b,arti) for r in G[v]) if x!='buta']; return len(s)>=2 and len(set(s))==1
if __name__=='__main__':
    print('kamar mandi',len(G),'rekaman',sum(map(len,G.values())))
    for arti in('longgar','ketat'):
        for b in LB:
            c=Counter(ruang(v,b,arti) for v in G); d=len(G)-c['tidak terekam']; lo,hi=c['cukup'],c['cukup']+c['berubah-ubah']; print(f'{arti} {b} cm:',dict(c),f'| cukup {100*lo/d:.0f}% sampai {100*hi/d:.0f}% dari {d}')
    print('ketat 60 stabil cukup:',sorted(v for v in G if ruang(v,60,'ketat')=='cukup' and stabil(v,60,'ketat')))
