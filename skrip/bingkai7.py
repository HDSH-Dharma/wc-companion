# Uji 5: pilih kamar mandi dan bingkai video yang memperlihatkan area ketat selebar 60 cm
import sys; sys.path.insert(0,'skrip')
from kunci4 import *
U5=P+'uji5/'; BUTUH=.60
def calon():
    import prevalensi5 as pv, kunci6 as k6
    K=json.load(open(P+'uji/kunci.json')); pakai={k['tempat'].lstrip('tv') for s in 'AB' for k in K[s].values()}|{k['tempat'].lstrip('tv') for k in json.load(open(P+'uji2/kunci.json')).values()}|{t[1:] for t in json.load(open(P+'uji3/kunci_ai.json'))}
    kembar={a[1:] for p in json.load(open('data/uji4/kembar.json')) for a in p}; J=dict(cukup=[],jebakan=[],sempit=[]); G=json.load(open(U5+'kunci6.json')); I={}
    for v in sorted(G):
        k,n=k6.ruang(G[v],BUTUH)
        if v[1:] in kembar or n<2: continue
        I[v]=[(r['id'],max(r['sisi'],key=lambda s:(s['d30'] if k=='tidak' else s['d40']*(s['l60']>=.7)))['g']) for r in G[v] if k6.rekaman(r,BUTUH)==k]
        if k=='cukup': J['cukup'].append(v)
        elif k=='tidak' and v[1:] not in pakai and pv.stabil(v,60,'longgar'): J['jebakan' if pv.ruang(v,60,'longgar')=='cukup' else 'sempit'].append(v)
    r=random.Random(505); [r.shuffle(J[k]) for k in('jebakan','sempit')]; return J,I
def satu9(a):
    jenis,v,ids=a; B=f"{ROOT}/{'Training' if v[0]=='t' else 'Validation'}"; juara=None; galat=''
    for i,g in ids[:3]:
        try:
            z=zipfile.ZipFile(io.BytesIO(get(f'{B}/{i}/vga_wide_intrinsics.zip'))); nm=[n for n in z.namelist() if n.endswith('.pincam')]; t0=min(float(n.rsplit('_',1)[1][:-7]) for n in nm); tr=np.loadtxt(io.BytesIO(get(f'{B}/{i}/lowres_wide.traj'))); pc=np.array([float(w) for w in z.read(nm[len(nm)//2]).split()]); fx,cx,cy=pc[2],pc[4],pc[5]
            p=P+f'tmp/k{i}_{os.getpid()}.ply'; open(p,'wb').write(get(f'{B}/{i}/{i}_3dod_mesh.ply')); V=baca(p); os.remove(p); _,q,L,W=berdiri(V,T[i][0]); m0,m1=L/2-.40,L/2+.30; sz=T[i][0][6]
            kl=[q(mm*L/2,nn*W/2*.8,sz*.5) for mm in(-.4,.2,.85) for nn in(-1,1)]; la=[q(m,g*(W/2+d),0) for m in(m0,(m0+m1)/2,m1) for d in(.05,BUTUH/2,BUTUH-.02)]
            def pr(Q,A,t): c=(A@np.asarray(Q).T).T+t; zc=np.where(c[:,2]>.05,c[:,2],np.nan); return fx*c[:,0]/zc+cx,fx*c[:,1]/zc+cy,zc
            dl=lambda u,w:(u>12)&(u<628)&(w>12)&(w<468); C=[]
            for n,row in enumerate(tr):
                if n<3 or n>len(tr)-4: continue
                A=R(row[1:4]); t=row[4:7]; u,w,zc=pr(kl,A,t); jr=np.nanmean(zc)
                if not(.9<jr<3.2): continue
                gerak=np.linalg.norm(tr[n+2][1:4]-tr[n-2][1:4])+np.linalg.norm(-R(tr[n+2][1:4]).T@tr[n+2][4:7]+R(tr[n-2][1:4]).T@tr[n-2][4:7]); sk=np.nan_to_num(dl(u,w)).mean()+1.6*np.nan_to_num(dl(*pr(la,A,t)[:2])).mean(); (gerak<=.4) and C.append((sk-gerak*.6-abs(jr-1.9)*.2,row,jr,gerak))
            C.sort(key=lambda c:-c[0])
            for _,row,jr,gerak in C[::max(1,len(C)//250)][:25]+C[:10]:
                A=R(row[1:4]); t=row[4:7]; u,w,zc=pr(V,A,t); ok=np.isfinite(zc)&(u>0)&(u<640)&(w>0)&(w<480); Z=np.full((48,64),99.); np.minimum.at(Z,((w[ok]//10).astype(int),(u[ok]//10).astype(int)),zc[ok])
                dalam=lambda Q:float(np.mean([bool(np.isfinite(c) and dl(a_,b_)) for a_,b_,c in zip(*pr(Q,A,t))])); lihat=lambda Q:float(np.mean([0. if not np.isfinite(c) or not dl(a_,b_) else float(Z[int(b_//10),int(a_//10)]>c-.18) for a_,b_,c in zip(*pr(Q,A,t))]))
                k=lihat(kl); l=lihat(la) if jenis=='cukup' else dalam(la); s=k+1.6*l-gerak*.6-abs(jr-1.9)*.2
                if juara is None or s>juara['s']: juara=dict(s=s,k=k,l=l,row=row,jr=jr,gerak=gerak,i=i,t0=t0,q=q,L=L,W=W,g=g,kam=(fx,cx,cy),m0=m0,m1=m1)
        except Exception as e: galat=repr(e)[:100]
    if juara is None: return dict(tempat=v,jenis=jenis,ok=False,galat=galat)
    j=juara; q,row,(fx,cx,cy)=j['q'],j['row'],j['kam']; A=R(row[1:4]); t=np.array(row[4:7]); f=f'{v}.jpg'; g_=U5+'foto/'+f
    for _ in range(2):
        subprocess.run(['timeout','25','ffmpeg','-loglevel','quiet','-y','-noautorotate','-ca_file','/root/.ccr/ca-bundle.crt','-ss',f"{row[0]-j['t0']:.3f}",'-i',f"{B}/{j['i']}/{j['i']}.mov",'-frames:v','1','-q:v','3',g_],env=dict(os.environ,http_proxy=os.environ['HTTPS_PROXY']))
        if os.path.exists(g_) and os.path.getsize(g_)>20000: break
    naik=A@np.array([0,0,1.]); put=int(round(math.degrees(math.atan2(naik[0],-naik[1]))/90))%4
    def garis(P0,P1):
        o=[]
        for x in np.linspace(0,1,13): c_=A@(P0+(P1-P0)*x)+t; o.append([float(fx*c_[0]/c_[2]+cx)/640,float(fx*c_[1]/c_[2]+cy)/480] if c_[2]>.15 else None)
        return o
    n0,n1=j['g']*j['W']/2,j['g']*(j['W']/2+BUTUH); m0,m1=j['m0'],j['m1']
    return dict(tempat=v,jenis=jenis,ok=os.path.exists(g_) and os.path.getsize(g_)>20000,id=j['i'],g=j['g'],berkas=f,putar=put,kloset=j['k'],lantai=j['l'],gerak=float(j['gerak']),jarak=float(j['jr']),tepi=[garis(q(m0,n0,0),q(m1,n0,0)),garis(q(m1,n0,0),q(m1,n1,0)),garis(q(m1,n1,0),q(m0,n1,0)),garis(q(m0,n1,0),q(m0,n0,0))])
if __name__=='__main__':
    J,I=calon(); print({k:len(v) for k,v in J.items()},flush=True); n=14; L=[('cukup',v,I[v]) for v in J['cukup']]+[(k,v,I[v]) for x in zip(J['jebakan'][:n+7],J['sempit'][:n+7]) for k,v in zip(('jebakan','sempit'),x)]
    with ProcessPoolExecutor(6) as ex, open(U5+'bingkai.jsonl','w') as w:
        for h in ex.map(satu9,L): w.write(json.dumps(h)+'\n'); w.flush(); print(h['jenis'],h['tempat'],h['ok'],round(h.get('kloset',0),2),round(h.get('lantai',0),2),round(h.get('gerak',9),2),h.get('galat',''),flush=True)
    print('selesai',flush=True)
