# Ukuran KETAT dan LONGGAR untuk semua rekaman, plus denah berpusat di kloset untuk mencari kembaran
import sys; sys.path.insert(0,'skrip')
from tempat_berdiri import *
def ketat(V,b):
    x,y,z,a,sx,sy,sz=b; fl=z-sz/2; ex=np.array([math.cos(a),math.sin(a)]); ey=np.array([-math.sin(a),math.cos(a)]); f,s,L,W=(ex,ey,sx,sy) if sx>=sy else (ey,ex,sy,sx)
    d=V[:,:2]-[x,y]; m=d@f; n=d@s; h=V[:,2]-fl; k=(h>.1)&(h<1); de=lambda u:int((k&(abs(n)<W/2*.9)&(u>L/2-.12)&(u<L/2+.12)).sum()); sg=1 if de(m)<de(-m) else -1; ff=sg*m; O={}
    for g in(1,-1):
        J=[]
        for i in range(16):
            q=np.sort((g*n)[k&(ff>=L/2-.50+i*.05)&(ff<L/2-.45+i*.05)&(g*n>W/2+TEPI)]); J.append(float(q[4]-W/2) if len(q)>=5 else 9.)
        O[g]=min(J)
    # denah 4 x 3 m, sisi kiri/kanan dari sudut pandang orang yang duduk
    kanan=np.cross(np.append(f*sg,0),np.append(s,0))[2]; X=n*(-1 if kanan>0 else 1); H,_,_=np.histogram2d(ff[k],X[k],bins=[np.arange(-.6,2.41,.1),np.arange(-2,2.01,.1)]); return O,L,W,np.log1p(H).astype('float32')
def satu7(a):
    i,v,s=a; p=P+f'tmp/q{i}.ply'
    try:
        open(p,'wb').write(get(f'{ROOT}/{s}/{i}/{i}_3dod_mesh.ply')); V=baca(p); K,L,W,H=ketat(V,T[i][0]); B,_,_,_=berdiri(V,T[i][0]); r=dict(ketat=max(K.values())*100,longgar=max(o[0] for o in B.values())*100,L=L,W=W),H
    except Exception as e: r=dict(galat=repr(e)[:80]),None
    if os.path.exists(p): os.remove(p)
    return dict(id=i,visit=v,**r[0]),r[1]
if __name__=='__main__':
    U4=P+'uji4/'; L=[(r['video_id'],('t' if r['fold']=='Training' else 'v')+r['visit_id'],r['fold']) for r in csv.DictReader(open(P+'meta_raw.csv')) if r['visit_id']!='NA' and len(T.get(r['video_id'],[]))==1]; D={}
    with ProcessPoolExecutor(8) as ex, open(U4+'ukuran.jsonl','w') as w:
        for r,H in ex.map(satu7,L,chunksize=4):
            w.write(json.dumps(r)+'\n'); w.flush()
            if H is not None: D[r['id']]=H
    np.savez_compressed(U4+'denah.npz',**D); print('selesai',len(L),len(D))
