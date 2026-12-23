# Ukuran dua arti untuk semua rekaman, dan apakah lantai di areanya benar-benar terekam (kisi 10 cm)
import sys; sys.path.insert(0,'skrip')
from kunci4 import *
LEBAR=(.55,.60,.75)
def satu10(a):
    i,v,s=a; p=P+f'tmp/m{i}.ply'
    try:
        open(p,'wb').write(get(f'{ROOT}/{s}/{i}/{i}_3dod_mesh.ply')); V=baca(p); x,y,z,an,sx,sy,sz=T[i][0]; fl=z-sz/2; ex=np.array([math.cos(an),math.sin(an)]); ey=np.array([-math.sin(an),math.cos(an)]); f,s_,L,W=(ex,ey,sx,sy) if sx>=sy else (ey,ex,sy,sx)
        d=V[:,:2]-[x,y]; m=d@f; n=d@s_; h=V[:,2]-fl; k=(h>.1)&(h<1); de=lambda u:int((k&(abs(n)<W/2*.9)&(u>L/2-.12)&(u<L/2+.12)).sum()); sg=1 if de(m)<de(-m) else -1; ff=sg*m; K=ketat(V,T[i][0])[0]; B=berdiri(V,T[i][0])[0]; S=[]
        def lantai(g,m0,m1,lb):
            q=(abs(h)<.10)&(ff>=m0)&(ff<m1)&(g*n>W/2)&(g*n<W/2+lb); H,_,_=np.histogram2d(ff[q],g*n[q],bins=[np.linspace(m0,m1,max(2,round((m1-m0)/.1)+1)),np.linspace(W/2,W/2+lb,round(lb/.1)+1)]); return round(float((H>=2).mean()),2)
        for g in(1,-1): S.append(dict(ketat=K[g]*100,longgar=B[g][0]*100,lantai_ketat=[lantai(g,L/2-.5,L/2+.3,b) for b in LEBAR],lantai_longgar=[lantai(g,B[g][1],B[g][2],b) for b in LEBAR]))
        r=dict(sisi=S)
    except Exception as e: r=dict(galat=repr(e)[:80])
    if os.path.exists(p): os.remove(p)
    return dict(id=i,visit=v,**r)
if __name__=='__main__':
    L=[(r['video_id'],('t' if r['fold']=='Training' else 'v')+r['visit_id'],r['fold']) for r in csv.DictReader(open(P+'meta_raw.csv')) if r['visit_id']!='NA' and len(T.get(r['video_id'],[]))==1]
    with ProcessPoolExecutor(8) as ex, open(P+'uji5/ukuran.jsonl','w') as w:
        for r in ex.map(satu10,L,chunksize=4): w.write(json.dumps(r)+'\n'); w.flush()
    print('selesai',len(L))
