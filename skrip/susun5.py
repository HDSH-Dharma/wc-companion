import json,random,base64,io,os,sys; sys.path.insert(0,'skrip')
from lihat5 import U,tegak,titik
O='lembar-cek-uji5/'; BUANG={'t422516':'ada orang di cermin','t421010':'difoto dari luar, area tertutup tembok','t435326':'difoto dari luar, area tertutup tembok','t484266':'difoto dari luar, area tertutup kusen'}
H=[h for h in map(json.loads,open(U+'bingkai.jsonl')) if h['ok'] and h['kloset']>=.5 and h['lantai']>=.65 and h['tempat'] not in BUANG]; urut=[h['tempat'] for h in H]; random.Random(511).shuffle(H); D=[];F=[]; P={}
for n,h in enumerate(H,1):
    b=io.BytesIO(); tegak(h,1000).save(b,'JPEG',quality=80,optimize=True); i=f'q{n:02d}'; q=[p for g in titik(h) for p in g]; D.append(dict(id=i,k=[[round(c,4) for c in p] for p in q])); F.append(dict(id=i,b='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode())); P[i]=dict(tempat=h['tempat'],jenis=h['jenis'])
for f in os.listdir(O):
    if f.endswith('.json'): os.remove(O+f)
for k in range(0,len(F),10): open(O+f'foto{k//10+1}.json','w').write('[\n'+',\n'.join(map(json.dumps,F[k:k+10]))+'\n]')
open(O+'data.json','w').write('[\n'+',\n'.join(map(json.dumps,D))+'\n]'); json.dump(dict(peta=P,urutan=urut,buang=BUANG),open(U+'peta_cek.json','w'),indent=0,ensure_ascii=False)
from collections import Counter; print(len(D),Counter(p['jenis'] for p in P.values()),sum(os.path.getsize(O+f) for f in os.listdir(O))//1000,'KB')
