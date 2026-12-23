# Cari bingkai video yang memperlihatkan kloset dan seluruh area berdiri (maks 75 cm), tidak terhalang, kamera pelan
import sys; sys.path.insert(0,'skrip')
from tempat_berdiri import *
def cari(a):
    v,i,balik=a; B=f"{ROOT}/{'Training' if v[0]=='t' else 'Validation'}"
    try:
        z=zipfile.ZipFile(io.BytesIO(get(f'{B}/{i}/vga_wide_intrinsics.zip'))); nm=[n for n in z.namelist() if n.endswith('.pincam')]; t0=min(float(n.rsplit('_',1)[1][:-7]) for n in nm); tr=np.loadtxt(io.BytesIO(get(f'{B}/{i}/lowres_wide.traj'))); pc=np.array([float(w) for w in z.read(nm[len(nm)//2]).split()]); fx,cx,cy=pc[2],pc[4],pc[5]
        p=P+f'tmp/b{i}_{os.getpid()}.ply'; open(p,'wb').write(get(f'{B}/{i}/{i}_3dod_mesh.ply')); V=baca(p); os.remove(p); O,q,L,W=berdiri(V,T[i][0]); G=sorted(O,key=lambda g:-O[g][0]); g=G[1] if balik else G[0]; D,m0,m1,J=O[g]; Dg=min(D,.75); sz=T[i][0][6]
        kl=[q(mm*L/2,nn*W/2*.8,sz*.5) for mm in(-.6,0,.8) for nn in(-1,1)]; la=[q(m,g*(W/2+d),0) for m in(m0,(m0+m1)/2,m1) for d in(.05,Dg/2,Dg-.02)]
        def pr(Q,A,t): c=(A@np.asarray(Q).T).T+t; zc=np.where(c[:,2]>.05,c[:,2],np.nan); return fx*c[:,0]/zc+cx,fx*c[:,1]/zc+cy,zc
        dl=lambda u,w:(u>18)&(u<622)&(w>18)&(w<462); C=[]
        for n,row in enumerate(tr):
            if n<3 or n>len(tr)-4: continue
            A=R(row[1:4]); t=row[4:7]; u,w,zc=pr(kl,A,t); jr=np.nanmean(zc)
            if not(.7<jr<3.8): continue
            gerak=np.linalg.norm(tr[n+2][1:4]-tr[n-2][1:4])+np.linalg.norm(-R(tr[n+2][1:4]).T@tr[n+2][4:7]+R(tr[n-2][1:4]).T@tr[n-2][4:7])
            sk=np.nan_to_num(dl(u,w)).mean()+1.6*np.nan_to_num(dl(*pr(la,A,t)[:2])).mean(); C.append((sk-min(gerak,1.)*.5-abs(jr-1.9)*.08,sk,row,jr,gerak))
        C.sort(key=lambda c:-c[0]); best=None
        for _,sk,row,jr,gerak in C[::max(1,len(C)//250)][:30]+C[:10]:
            A=R(row[1:4]); t=row[4:7]; u,w,zc=pr(V,A,t); ok=np.isfinite(zc)&(u>0)&(u<640)&(w>0)&(w<480); Z=np.full((48,64),99.); np.minimum.at(Z,((w[ok]//10).astype(int),(u[ok]//10).astype(int)),zc[ok])
            def lihat(Q): return float(np.mean([0. if not np.isfinite(c) or not dl(a_,b_) else float(Z[int(b_//10),int(a_//10)]>c-.18) for a_,b_,c in zip(*pr(Q,A,t))]))
            k,l=lihat(kl),lihat(la); s=k+1.6*l-min(gerak,1.)*.5
            if best is None or s>best[0]: best=(s,k,l,row,jr,gerak)
        s,k,l,row,jr,gerak=best; A=R(row[1:4]); t=np.array(row[4:7]); f=f'{v}_5.jpg'; g_=U3+'foto/'+f
        for _ in range(2):
            subprocess.run(['timeout','25','ffmpeg','-loglevel','quiet','-y','-noautorotate','-ss',f"{row[0]-t0:.3f}",'-i',f'{B}/{i}/{i}.mov','-frames:v','1','-q:v','3',g_],env=os.environ)
            if os.path.exists(g_) and os.path.getsize(g_)>20000: break
        naik=A@np.array([0,0,1.]); put=int(round(math.degrees(math.atan2(naik[0],-naik[1]))/90))%4
        def garis(P0,P1):
            o=[]
            for x in np.linspace(0,1,13): c_=A@(P0+(P1-P0)*x)+t; o.append([float(fx*c_[0]/c_[2]+cx)/640,float(fx*c_[1]/c_[2]+cy)/480] if c_[2]>.15 else None)
            return o
        n0,n1=g*W/2,g*(W/2+Dg); return dict(tempat=v,ok=os.path.exists(g_),id=i,cm=D*100,berkas=f,putar=put,kloset=k,lantai=l,gerak=float(gerak),jarak=float(jr),tepi=[garis(q(m0,n0,0),q(m1,n0,0)),garis(q(m1,n0,0),q(m1,n1,0)),garis(q(m1,n1,0),q(m0,n1,0)),garis(q(m0,n1,0),q(m0,n0,0))])
    except Exception as e: return dict(tempat=v,ok=False,galat=repr(e)[:120])
if __name__=='__main__':
    K=json.load(open(U3+'kunci_berdiri.json')); B={h['tempat']:h for h in map(json.loads,open(U3+'berdiri.jsonl')) if h['ok']}; L=[(t,B[t]['id'],t in('t423964','t481527')) for t,k in K.items() if k['status']=='tanya' or 'terlihat' in k['status']]; print(len(L),flush=True)
    with ProcessPoolExecutor(5) as ex, open(U3+'bingkai5.jsonl','w') as w:
        for h in ex.map(cari,L): w.write(json.dumps(h)+'\n'); w.flush(); print(h['tempat'],h['ok'],round(h.get('cm',0)),round(h.get('kloset',0),2),round(h.get('lantai',0),2),round(h.get('gerak',9),2),h.get('galat',''),flush=True)
    print('selesai',flush=True)
