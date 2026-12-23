"""Unduh mesh -> ukur ruang kloset -> hapus mesh. Bisa dilanjutkan kalau terputus."""
import json,csv,os,sys,time,urllib.request; sys.path.insert(0,'skrip')
from concurrent.futures import ProcessPoolExecutor,as_completed
from ukur_ruang import baca,ukur
P='data/'; T=json.load(open(P+'kloset_semua.json')); O=P+'ukuran_train.jsonl'; os.makedirs(P+'tmp',exist_ok=True)
sudah={json.loads(l)['id'] for l in open(O)} if os.path.exists(O) else set()
R=[r for r in csv.DictReader(open(P+'meta_raw.csv')) if r['video_id'] in T and r['fold']=='Training' and len(T[r['video_id']])==1 and r['visit_id']!='NA' and r['video_id'] not in sudah]
def kerja(r):
    i=r['video_id']; f=P+f'tmp/{i}.ply'; e=None
    for c in range(3):
        try:
            with urllib.request.urlopen(f'https://docs-assets.developer.apple.com/ml-research/datasets/arkitscenes/v1/raw/Training/{i}/{i}_3dod_mesh.ply',timeout=40) as u, open(f,'wb') as w: w.write(u.read())
            m=ukur(baca(f),T[i][0]); os.remove(f); return dict(id=i,visit=r['visit_id'],sky=r['sky_direction'],**m)
        except Exception as x: e=repr(x)[:90]; time.sleep(1)
    if os.path.exists(f): os.remove(f)
    return dict(id=i,visit=r['visit_id'],gagal=e)
if __name__=='__main__':
    t=time.time(); n=g=0; print('antre',len(R),flush=True)
    with ProcessPoolExecutor(int(sys.argv[1])) as ex, open(O,'a') as w:
        for a in as_completed([ex.submit(kerja,r) for r in R]):
            d=a.result(); n+=1
            if 'gagal' in d: g+=1; continue
            w.write(json.dumps(d)+'\n'); w.flush()
            if n%200==0: print(n,'gagal',g,round(time.time()-t),'dtk',flush=True)
    print('selesai',n,'gagal',g,round(time.time()-t),'dtk')
