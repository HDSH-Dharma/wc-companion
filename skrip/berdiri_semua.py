import sys; sys.path.insert(0,'skrip')
from tempat_berdiri import *
def satu6(a):
    i,v,s=a; p=P+f'tmp/a{i}.ply'
    try:
        open(p,'wb').write(get(f'{ROOT}/{s}/{i}/{i}_3dod_mesh.ply')); V=baca(p); O,q,L,W=berdiri(V,T[i][0]); d=sorted((o[0]*100 for o in O.values()),reverse=True); r=dict(lega=d[0],lain=d[1])
    except Exception as e: r=dict(galat=repr(e)[:80])
    if os.path.exists(p): os.remove(p)
    return dict(id=i,visit=v,**r)
if __name__=='__main__':
    L=[(r['video_id'],('t' if r['fold']=='Training' else 'v')+r['visit_id'],r['fold']) for r in csv.DictReader(open(P+'meta_raw.csv')) if r['visit_id']!='NA' and len(T.get(r['video_id'],[]))==1]
    with ProcessPoolExecutor(6) as ex, open(P+'berdiri_semua.jsonl','w') as w:
        for r in ex.map(satu6,L,chunksize=4): w.write(json.dumps(r)+'\n'); w.flush()
    print('selesai',len(L))
