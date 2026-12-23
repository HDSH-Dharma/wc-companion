# Denah berwarna dari atas untuk pasangan calon kembar (nomor kunjungan berdekatan dan warnanya mirip)
import sys; sys.path.insert(0,'skrip')
from warna4 import *
from PIL import Image,ImageDraw
def denah(a):
    i,v,s=a; p=P+f'tmp/d{i}.ply'
    try:
        open(p,'wb').write(get(f'{ROOT}/{s}/{i}/{i}_3dod_mesh.ply')); V,C=baca_warna(p); x,y,z,an,sx,sy,sz=T[i][0]; fl=z-sz/2; ex=np.array([math.cos(an),math.sin(an)]); ey=np.array([-math.sin(an),math.cos(an)]); f,sm,L,W=(ex,ey,sx,sy) if sx>=sy else (ey,ex,sy,sx); d=V[:,:2]-[x,y]; m=d@f; n=d@sm; h=V[:,2]-fl
        k=(h>.1)&(h<1); de=lambda u:int((k&(abs(n)<W/2*.9)&(u>L/2-.12)&(u<L/2+.12)).sum()); sg=1 if de(m)<de(-m) else -1; kan=np.cross(np.append(f*sg,0),np.append(sm,0))[2]; X=n*(-1 if kan>0 else 1); Y=sg*m; q=(h<1.6)&(abs(X)<1.7)&(Y>-.7)&(Y<2.3); o=np.argsort(h[q]); I=np.full((240,272,3),255,'uint8'); I[((Y[q][o]+.7)*80).astype(int).clip(0,239),((X[q][o]+1.7)*80).astype(int).clip(0,271)]=C[q][o]
        r=(v,I)
    except Exception as e: r=(v,None)
    if os.path.exists(p): os.remove(p)
    return r
if __name__=='__main__':
    U=P+'uji4/'; A=[(s,a,b) for s,a,b in json.load(open(U+'calon_kembar.json')) if s>=.85]+[(9,'t423956','t423964')]; V=sorted({v for _,a,b in A for v in(a,b)}); F={}
    for r in csv.DictReader(open(P+'meta_raw.csv')):
        v=('t' if r['fold']=='Training' else 'v')+r['visit_id']
        if v in V and v not in F and len(T.get(r['video_id'],[]))==1: F[v]=(r['video_id'],v,r['fold'])
    with ProcessPoolExecutor(8) as ex: D=dict(ex.map(denah,F.values()))
    for h in range(0,len(A),18):
        M=Image.new('RGB',(3*565,6*265),'white'); d=ImageDraw.Draw(M)
        for k,(s,a,b) in enumerate(A[h:h+18]):
            x,y=(k%3)*565,(k//3)*265; d.text((x+4,y+3),f'{h+k+1}: {a} | {b}  {s:.2f}',fill='black')
            for j,v in enumerate((a,b)):
                if D.get(v) is not None: M.paste(Image.fromarray(D[v]),(x+j*276,y+18))
        M.save(f'data/uji4/kembar{h//18+1}.png')
    print(len(A),'pasangan',len(V),'ruangan',sum(v is None for v in D.values()),'gagal')
