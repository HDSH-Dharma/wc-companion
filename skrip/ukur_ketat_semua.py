# Semua kamar mandi, ruang samping dengan bagian belakang yang diabaikan 20/10/5 cm
import sys,json,os; sys.path.insert(0,'skrip')
from concurrent.futures import ProcessPoolExecutor
from pilih_foto2 import get,T,P
from ukur_ruang import baca
from kunci_ketat import luas
D='https://docs-assets.developer.apple.com/ml-research/datasets/arkitscenes/v1/raw'
def satu(a):
    i,v,s=a; f=P+f'tmp/s{i}.ply'
    try:
        open(f,'wb').write(get(f'{D}/{s}/{i}/{i}_3dod_mesh.ply')); V=baca(f); r={str(m):luas(V,T[i][0],m/100,25,.10) for m in(20,10,5)}
    except Exception as e: r={'galat':str(e)[:80]}
    if os.path.exists(f): os.remove(f)
    return dict(id=i,visit=v,**r)
if __name__=='__main__':
    L=[(d['id'],'t'+str(d['visit']),'Training') for d in map(json.loads,open(P+'ukuran_train.jsonl'))]
    import csv; L+=[(r['video_id'],'v'+r['visit_id'],'Validation') for r in csv.DictReader(open(P+'meta_raw.csv')) if r['fold']=='Validation' and r['visit_id']!='NA' and len(T.get(r['video_id'],[]))==1]
    with ProcessPoolExecutor(8) as ex, open(P+'ketat_semua.jsonl','w') as w:
        for r in ex.map(satu,L,chunksize=4): w.write(json.dumps(r)+'\n'); w.flush()
    print('selesai',len(L))
