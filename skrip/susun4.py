import json,os,base64,random,sys; sys.path.insert(0,'skrip')
from gambar3 import U,foto
from susun_lembar import put
O='lembar-cek/'; K=json.load(open(U+'kunci_berdiri.json')); H=[]
for h in map(json.loads,open(U+'bingkai5.jsonl')):
    ok=h['ok'] and h['kloset']>=.5 and h['lantai']>=.65; K[h['tempat']].update(status='tanya' if ok else 'keluar: kloset atau area tidak cukup terlihat',foto=h.get('berkas'))
    if ok: H.append(h)
json.dump(K,open(U+'kunci_berdiri.json','w'),indent=0,ensure_ascii=False); random.Random(311).shuffle(H); D=[]; Q=[]; tmp='tmp/'
for n,h in enumerate(H,1):
    nm=f'k{n:02d}_0.jpg'; foto(dict(berkas=h['berkas'],putar=h['putar']),False,1100).save(tmp+nm,quality=80,optimize=True); T=lambda g:[[round(c,4) for c in put[h['putar']](*q)] for q in g if q]; q=[p for g in h['tepi'] for p in g]; lega=h['cm']>=75
    D.append(dict(id=f'z{n:02d}',tempat=h['tempat'],cm=round(h['cm'],1),lega=lega,foto=[dict(f=nm,h=T(q) if all(q) else None,m=None,l=[dict(w=int(i==2 and not lega),p=T(g)) for i,g in enumerate(h['tepi']) if sum(p is not None for p in g)>1])])); Q.append((n,dict(f=nm,b='data:image/jpeg;base64,'+base64.b64encode(open(tmp+nm,'rb').read()).decode())))
for f in os.listdir(O):
    if f.startswith('gambar'): os.remove(O+f)
for k in sorted({(n-1)//8+1 for n,_ in Q}): open(O+f'gambar{k}.json','w').write('[\n'+',\n'.join(json.dumps(x) for n,x in Q if (n-1)//8+1==k)+'\n]')
open(O+'data.json','w').write('[\n'+',\n'.join(json.dumps(d,separators=(',',':')) for d in D)+'\n]'); json.dump({d['id']:dict(tempat=d['tempat'],cm=d['cm'],lega=d['lega']) for d in D},open(U+'peta_putaran3.json','w')); print(len(D),'lega',sum(d['lega'] for d in D),os.listdir(O))
