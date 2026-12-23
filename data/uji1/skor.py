import json,itertools
import numpy as np
exec(open('data/uji1/jawab.py').read()); K=json.load(open('data/uji1/kunci.json'))
E={}
for m in dict.fromkeys(k[0] for k in A):
    if (m,'B') not in A: continue
    for jl,nm in((True,'jelas'),(False,'terhalang')):
        g={'depan':{},'samping':{}}; c=dict(n=0,benar=0,tdk=0,salahmuat=0,u=0,muat=0,benarmuat=0,ragu_tdk=0); seen=set()
        for s in 'AB':
            for i,a in enumerate(A[m,s],1):
                k=K[s][f'p{i:02d}']
                if k['jelas']!=jl: continue
                for j,u in enumerate(('depan','samping')):
                    g[u].setdefault(k['tempat'],[]).append(abs(a[j]-k[u])); 
                    key=(k['tempat'],u,k['butuh_'+u])
                    if key in seen: continue
                    seen.add(key); y=k[u]>=k['butuh_'+u]; d=a[2+j]; c['n']+=1; c['muat']+=y; c['tdk']+=not y; c['u']+=d=='u'; c['benar']+=(d=='f')==y and d!='u'; c['salahmuat']+=(not y) and d=='f'; c['benarmuat']+=y and d=='f'; c['ragu_tdk']+=(not y) and d=='u'
        e={u:{t:np.mean(v) for t,v in g[u].items()} for u in g}; E[m,nm]=e
        print(f"{m:7s} {nm:9s} galat depan {np.mean(list(e['depan'].values())):4.0f} (tengah {np.median(list(e['depan'].values())):.0f}) | samping {np.mean(list(e['samping'].values())):4.0f} (tengah {np.median(list(e['samping'].values())):.0f}) | butir {c['n']}: benar {c['benar']}, ragu {c['u']} | salah bilang muat {c['salahmuat']}/{c['tdk']} | muat dikenali {c['benarmuat']}/{c['muat']}")
rng=np.random.default_rng(0)
for m in ('sonnet','opus'):
    if (m,'jelas') not in E: continue
    for u in('depan','samping'):
        t=list(E['kosong','jelas'][u]); d=np.array([E['kosong','jelas'][u][x]-E[m,'jelas'][u][x] for x in t]); p=np.mean([abs(np.dot(s,d))>=abs(d.sum())-1e-9 for s in itertools.product([-1,1],repeat=len(d))]); print(m,u,'galat turun rata-rata',round(d.mean(),1),'cm p=',round(p,3))
    r=[];tr=[]
    for u in(0,1):
        by={}
        for s in 'AB':
            for i,a in enumerate(A[m,s],1):
                k=K[s][f'p{i:02d}']
                if k['jelas']: by.setdefault(k['tempat'],[[],k[('depan','samping')[u]]])[0].append(a[u])
        x=[np.mean(v[0]) for v in by.values()]; y=[v[1] for v in by.values()]; print('  korelasi',('depan','samping')[u],round(np.corrcoef(np.argsort(np.argsort(x)),np.argsort(np.argsort(y)))[0,1],2))
