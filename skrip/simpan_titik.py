# Simpan titik di sekitar kloset dalam koordinat kloset (maju, samping, tinggi; cm) supaya tidak perlu mengunduh ulang
import sys; sys.path.insert(0,'skrip')
from kunci4 import *
O=P+'uji5/titik/'
def simpan(a):
    i,v,s=a; f=O+f'{i}.npz'
    if os.path.exists(f): return 1
    p=P+f'tmp/n{i}.ply'
    try:
        open(p,'wb').write(get(f'{ROOT}/{s}/{i}/{i}_3dod_mesh.ply')); V=baca(p); x,y,z,an,sx,sy,sz=T[i][0]; fl=z-sz/2; ex=np.array([math.cos(an),math.sin(an)]); ey=np.array([-math.sin(an),math.cos(an)]); q,s_,L,W=(ex,ey,sx,sy) if sx>=sy else (ey,ex,sy,sx)
        d=V[:,:2]-[x,y]; m=d@q; n=d@s_; h=V[:,2]-fl; k=(h>.1)&(h<1); de=lambda u:int((k&(abs(n)<W/2*.9)&(u>L/2-.12)&(u<L/2+.12)).sum()); sg=1 if de(m)<de(-m) else -1; ff=sg*m; c=(abs(ff)<1.5)&(abs(n)<1.6)&(h>-.2)&(h<1.3); np.savez_compressed(f,t=np.round(np.c_[ff[c],n[c],h[c]]*1000).astype('int16'),lw=[L,W,sz],visit=v); r=1
    except Exception as e: r=0
    if os.path.exists(p): os.remove(p)
    return r
if __name__=='__main__':
    L=[(r['video_id'],('t' if r['fold']=='Training' else 'v')+r['visit_id'],r['fold']) for r in csv.DictReader(open(P+'meta_raw.csv')) if r['visit_id']!='NA' and len(T.get(r['video_id'],[]))==1]
    with ProcessPoolExecutor(8) as ex: print('selesai',sum(ex.map(simpan,L,chunksize=4)),len(L))
