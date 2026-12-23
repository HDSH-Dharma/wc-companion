import json,random,os,sys; sys.path.insert(0,'skrip')
from gambar3 import U,foto
K=json.load(open(U+'kunci_berdiri.json')); P=json.load(open(U+'peta_putaran3.json')); J=json.load(open(U+'jawaban_putaran3.json')); B={h['tempat']:h for h in map(json.loads,open(U+'berdiri.jsonl')) if h['ok']}; F={h['tempat']:h for h in map(json.loads,open(U+'bingkai5.jsonl')) if h['ok']}
S={}
for t,k in K.items():
    if k['status'].startswith('pas') and t!='v381893': S[t]=(k['cm'],B[t]['berkas'],B[t]['putar'],'putaran 1-2')
for z,a in J.items():
    if a['nilai']==1 or (a['nilai']==2 and not P[z]['lega']): t=P[z]['tempat']; S[t]=(P[z]['cm'],F[t]['berkas'],F[t]['putar'],'putaran 3')
T=sorted(S); Q={}
for r in(1,2,3):
    X=T[:]; random.Random(400+r).shuffle(X); 
    for s,L in enumerate((X[:18],X[18:]),1):
        d=f'foto/uji3/r{r}s{s}'; os.makedirs(d,exist_ok=True)
        for n,t in enumerate(L,1): foto(dict(berkas=S[t][1],putar=S[t][2]),False,1000).save(f'{d}/p{n:02d}.jpg',quality=85); Q[f'r{r}s{s}p{n:02d}']=t
json.dump({t:dict(cm=v[0],foto=v[1],dari=v[3]) for t,v in S.items()},open(U+'kunci_ai.json','w'),indent=0); json.dump(Q,open(U+'peta_ai.json','w'),indent=0)
c=[v[0] for v in S.values()]; print(len(S),'<55',sum(x<55 for x in c),'55-75',sum(55<=x<75 for x in c),'>=75',sum(x>=75 for x in c),sorted(round(x,1) for x in c))
