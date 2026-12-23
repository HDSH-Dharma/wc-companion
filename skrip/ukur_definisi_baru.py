# Definisi dari Yamaguchi (2019): daerah pendamping mulai ~30 cm dari dinding belakang sampai ~30 cm di depan ujung kloset
import sys,json,os,math; sys.path.insert(0,'skrip')
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from pilih_foto2 import get,T,P
from ukur_ruang import baca,TEPI,ukur
D='https://docs-assets.developer.apple.com/ml-research/datasets/arkitscenes/v1/raw'
def sisi(V,b,mulai,lebih,n=25):
    x,y,z,a,sx,sy,sz=b; ex=np.array([math.cos(a),math.sin(a)]); ey=np.array([-math.sin(a),math.cos(a)])
    maju,samp,L,W=(ex,ey,sx,sy) if sx>=sy else (ey,ex,sy,sx); d=V[:,:2]-[x,y]; m=d@maju; s=d@samp; h=V[:,2]-(z-sz/2); k=(h>.10)&(h<1.0)
    dk=lambda u:int((k&(abs(s)<W/2*.9)&(u>L/2-.12)&(u<L/2+.12)).sum()); f=m if dk(m)<dk(-m) else -m
    def q(u):
        t=np.sort(u[k&(f>-L/2+mulai)&(f<L/2+lebih)&(u>W/2+TEPI)]); return float(t[n-1]-W/2) if len(t)>=n else None
    v=[w for w in(q(s),q(-s)) if w is not None]; return max(v)*100 if len(v)==2 else None
def satu(a):
    i,v,s=a; f=P+f'tmp/d{i}.ply'
    try:
        open(f,'wb').write(get(f'{D}/{s}/{i}/{i}_3dod_mesh.ply')); V=baca(f); b=T[i][0]; dp=ukur(V,b)['depan']; r=dict(samping=sisi(V,b,.20,.30),samping_lama=sisi(V,b,.20,0),depan=None if dp is None else dp*100)
    except Exception as e: r=dict(galat=str(e)[:80])
    if os.path.exists(f): os.remove(f)
    return dict(id=i,visit=v,**r)
if __name__=='__main__':
    import csv
    L=[(r['video_id'],('t' if r['fold']=='Training' else 'v')+r['visit_id'],r['fold']) for r in csv.DictReader(open(P+'meta_raw.csv')) if r['visit_id']!='NA' and len(T.get(r['video_id'],[]))==1]
    with ProcessPoolExecutor(8) as ex, open(P+'definisi_baru.jsonl','w') as w:
        for r in ex.map(satu,L,chunksize=4): w.write(json.dumps(r)+'\n'); w.flush()
    print('selesai',len(L))
