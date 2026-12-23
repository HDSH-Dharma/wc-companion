# Foto + garis ukur untuk lembar cek kunci. Dua foto per kamar mandi, garis diproyeksikan dari model 3D.
import sys; sys.path.insert(0,'skrip')
from pilih_foto2 import *
U3=P+'uji3/'; ROOT='https://docs-assets.developer.apple.com/ml-research/datasets/arkitscenes/v1/raw'
def sampel():
    G=defaultdict(list)
    for l in open(P+'definisi_baru.jsonl'): d=json.loads(l); G[d['visit']].append(d)
    dua={'t'+k['tempat'] for k in json.load(open(P+'uji2/kunci.json')).values()}; K=json.load(open(P+'uji1/kunci.json')); satu={k['tempat'] for s in 'AB' for k in K[s].values()}
    M={}
    for v,g in sorted(G.items()):
        a=[x['samping'] for x in g if x['samping'] is not None]
        if a and v not in dua and v[1:] not in satu: M[v]=(float(np.median(a)),max(a)-min(a),[x['id'] for x in g if x['samping'] is not None])
    r=random.Random(303); k=[v for v in M if M[v][0]<35]; b=[v for v in M if M[v][0]>=75]; t=[v for v in M if 35<=M[v][0]<75]
    return [(v,*M[v]) for v in t+r.sample(k,12)+r.sample(b,16)]
def rangka(V,b):
    x,y,z,a,sx,sy,sz=b; fl=z-sz/2; ex=np.array([math.cos(a),math.sin(a)]); ey=np.array([-math.sin(a),math.cos(a)]); f,s,L,W=(ex,ey,sx,sy) if sx>=sy else (ey,ex,sy,sx)
    d=V[:,:2]-[x,y]; m=d@f; n=d@s; h=V[:,2]-fl; k=(h>.1)&(h<1); de=lambda u:int((k&(abs(n)<W/2*.9)&(u>L/2-.12)&(u<L/2+.12)).sum()); sg=1 if de(m)<de(-m) else -1; ff=sg*m
    def sm(u):
        q=np.sort(u[k&(ff>-L/2+.20)&(ff<L/2+.30)&(u>W/2+TEPI)]); return float(q[24]-W/2) if len(q)>=25 else None
    S={1:sm(n),-1:sm(-n)}; q=lambda mm,nn,hh:np.append(np.array([x,y])+f*sg*mm+s*nn,fl+hh); return S,q,L,W,sz
def satu(a):
    v,md,sb,ids=a; fold='Training' if v[0]=='t' else 'Validation'; B=f'{ROOT}/{fold}'; hasil=[]
    for i in ids[:3]:
        try:
            z=zipfile.ZipFile(io.BytesIO(get(f'{B}/{i}/vga_wide_intrinsics.zip'))); nm=[n for n in z.namelist() if n.endswith('.pincam')]; t0=min(float(n.rsplit('_',1)[1][:-7]) for n in nm); tr=np.loadtxt(io.BytesIO(get(f'{B}/{i}/lowres_wide.traj')))
            pc=np.array([float(w) for w in z.read(nm[len(nm)//2]).split()]); fx,cx,cy=pc[2],pc[4],pc[5]
            p=P+f'tmp/g{i}_{os.getpid()}.ply'; open(p,'wb').write(get(f'{B}/{i}/{i}_3dod_mesh.ply')); V=baca(p); os.remove(p); S,q,L,W,sz=rangka(V,T[i][0])
            if None in S.values(): continue
            g=max(S,key=S.get); D=S[g]; n0,n1=W/2,W/2+D; e=min(D,1.2)
            kl=[q(mm*L/2,nn*W/2*.8,sz*.5) for mm in(0,.8) for nn in(-1,0,1)]; la=[q(mm,g*(W/2+j),0) for mm in(0,L/2) for j in np.linspace(.08,e*.95,4)]
            def pr(Q,A,t):
                c=(A@np.asarray(Q).T).T+t; zc=np.where(c[:,2]>.05,c[:,2],np.nan); return fx*c[:,0]/zc+cx,fx*c[:,1]/zc+cy,zc
            dl=lambda u,w:(u>8)&(u<632)&(w>8)&(w<472); C=[]
            for row in tr:
                A=R(row[1:4]); t=row[4:7]; u,w,zc=pr(kl,A,t); jr=np.nanmean(zc)
                if not(.8<jr<3.5): continue
                C.append((np.nan_to_num(dl(u,w)).mean()+1.5*np.nan_to_num(dl(*pr(la,A,t)[:2])).mean()-abs(jr-1.8)*.1,row,jr))
            C.sort(key=lambda c:-c[0]); N=[]
            for sc,row,jr in C[::max(1,len(C)//300)][:24]:
                A=R(row[1:4]); t=row[4:7]; u,w,zc=pr(V,A,t); ok=np.isfinite(zc)&(u>0)&(u<640)&(w>0)&(w<480); Z=np.full((48,64),99.); np.minimum.at(Z,((w[ok]//10).astype(int),(u[ok]//10).astype(int)),zc[ok])
                def lihat(Q):
                    r=[]
                    for a_,b_,c_ in zip(*pr(Q,A,t)): r.append(0. if not np.isfinite(c_) or not dl(a_,b_) else float(Z[int(b_//10),int(a_//10)]>c_-.18))
                    return float(np.mean(r))
                N.append((lihat(kl)+1.5*lihat(la),lihat(kl),lihat(la),row,A.T@(-t),jr))
            if not N: continue
            N.sort(key=lambda c:-c[0]); a1=N[0]; cc=q(0,0,.4); arah=lambda c:math.atan2(*(c[4]-cc)[:2]); bd=lambda c:abs((arah(c)-arah(a1)+math.pi)%(2*math.pi)-math.pi); lain=[c for c in N[1:] if c[1]>=.5 and c[2]>=.4]; a2=max(lain,key=lambda c:bd(c)+c[0]*.3) if lain else None
            hasil.append((a1[0],i,t0,a1,a2,D,q,L,W,g,fx,cx,cy,B,V,sz,S))
        except Exception as x: galat=repr(x)[:80]
    if not hasil: return dict(tempat=v,md=md,ok=False)
    sc,i,t0,a1,a2,D,q,L,W,g,fx,cx,cy,B,V,sz,S=max(hasil,key=lambda h:h[0]); rec=dict(tempat=v,id=i,md=md,sebar=sb,kunci=D*100,sisi_lain=S[-g]*100,kloset=a1[1],lantai=a1[2],ok=a1[1]>=.5 and a1[2]>=.5,foto=[],lebar=W,panjang=L)
    if not rec['ok']: return rec
    for no,c in enumerate((a1,)):
        if c is None: continue
        row=c[3]; g_=U3+f'foto/{v}_{no}.jpg'; (os.path.exists(g_) and os.path.getsize(g_)>20000) or subprocess.run(['timeout','40','ffmpeg','-loglevel','quiet','-y','-noautorotate','-ss',f"{row[0]-t0:.3f}",'-i',f'{B}/{i}/{i}.mov','-frames:v','1','-q:v','3',g_],env=os.environ)
        if not os.path.exists(g_) or os.path.getsize(g_)<20000: continue
        A=R(row[1:4]); t=row[4:7]; naik=A@np.array([0,0,1.]); put=int(round(math.degrees(math.atan2(naik[0],-naik[1]))/90))%4
        def garis(P0,P1): # titik 2D per ruas, dipotong bila di belakang kamera
            o=[]
            for s in np.linspace(0,1,13):
                c_=A@(P0+(P1-P0)*s)+t; o.append([float(fx*c_[0]/c_[2]+cx)/640,float(fx*c_[1]/c_[2]+cy)/480] if c_[2]>.15 else None)
            return o
        n0,n1=g*W/2,g*(W/2+D); m0,m1=-L/2+.2,L/2+.3; E=[q(m0,n0,0),q(m1,n0,0),q(m1,n1,0),q(m0,n1,0)]; at=[q(m0,n1,.5),q(m1,n1,.5)]
        D2=S[-g]; l0,l1=-g*W/2,-g*(W/2+D2)
        rec['pose']=[float(z_) for z_ in row]; rec['kam']=[float(fx),float(cx),float(cy)]
        rec['foto'].append(dict(lain=[garis(q(m0,l0,0),q(m1,l0,0)),garis(q(m1,l0,0),q(m1,l1,0)),garis(q(m1,l1,0),q(m0,l1,0)),garis(q(m0,l1,0),q(m0,l0,0))],berkas=f'{v}_{no}.jpg',putar=put,hijau=[garis(E[0],E[1]),garis(E[1],E[2]),garis(E[3],E[0])],merah=[garis(E[2],E[3]),garis(E[3],at[0]),garis(at[0],at[1]),garis(at[1],E[2])]))
    # denah: titik 10-100 cm, sumbu kloset (maju ke bawah, sisi lega ke kanan)
    x,y=T[i][0][:2]; f=q(1,0,0)[:2]-q(0,0,0)[:2]; s=(q(0,1,0)[:2]-q(0,0,0)[:2])*g; d=V[:,:2]-[x,y]; h=V[:,2]-q(0,0,0)[2]; k=(h>.1)&(h<1); X,Y=(d[k]@s),(d[k]@f); H,_,_=np.histogram2d(Y,X,bins=[np.arange(-.9,2.11,.02),np.arange(-1.5,2.51,.02)]); np.save(U3+f'foto/{v}.npy',H.astype('uint16'))
    rec['ok']=bool(rec['foto']); return rec
if __name__=='__main__':
    J=json.load(open(U3+'jawaban_pemeriksa.json')); W_={v['tempat'] for v in json.load(open(U3+'peta_ulang.json')).values()}; W_|={j['tempat'] for j in J.values() if j['nilai'] in(1,2)}; L=[x for x in sampel() if x[0] in W_]; print('calon',len(L),flush=True)
    with ProcessPoolExecutor(4) as ex, open(U3+'dua_sisi.jsonl','w') as w:
        for h in ex.map(satu,L): w.write(json.dumps(h)+'\n'); w.flush(); print(h['tempat'],round(h['md']),h['ok'],round(h.get('kunci',0)),len(h.get('foto',[])),flush=True)
    print('selesai',flush=True)
