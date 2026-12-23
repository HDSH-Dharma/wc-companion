import json,csv,math,io,os,sys,zipfile,subprocess,urllib.request,random,time
sys.path.insert(0,'skrip')
import numpy as np,warnings; warnings.filterwarnings('ignore')
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from ukur_ruang import baca,TEPI
P='data/'; U=P+'uji2/'; B='https://docs-assets.developer.apple.com/ml-research/datasets/arkitscenes/v1/raw/Training'
T=json.load(open(P+'kloset_semua.json')); FX,CX,CY=535,312.4,236
def get(u):
    for c in range(3):
        try: return urllib.request.urlopen(u,timeout=40).read()
        except Exception as e: x=e; time.sleep(1)
    raise x
def R(w):
    t=np.linalg.norm(w); k=w/t; K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]); return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
def geometri(V,b):
    x,y,z,a,sx,sy,sz=b; fl=z-sz/2; ex=np.array([math.cos(a),math.sin(a)]); ey=np.array([-math.sin(a),math.cos(a)]); f,s,L,W=(ex,ey,sx,sy) if sx>=sy else (ey,ex,sy,sx)
    d=V[:,:2]-[x,y]; m=d@f; n=d@s; h=V[:,2]-fl; k=(h>.1)&(h<1)
    de=lambda u:int((k&(abs(n)<W/2*.9)&(u>L/2-.12)&(u<L/2+.12)).sum()); sg=1 if de(m)<de(-m) else -1; ff=sg*m
    def sm(u):
        q=np.sort(u[k&(ff>-L/2+.20)&(ff<L/2)&(u>W/2+TEPI)]); return float(q[24]-W/2) if len(q)>=25 else None
    q=lambda mm,nn,hh:np.append(np.array([x,y])+f*sg*mm+s*nn,fl+hh)
    kl=[q(mm*L/2,nn*W/2*.8,sz*.5) for mm in(0,.8) for nn in(-1,0,1)]
    S={1:sm(n),-1:sm(-n)}; lega=max(S,key=lambda i:S[i] or 0); lan={i:[q(0,i*(W/2+j),.0) for j in np.linspace(.1,min((S[i] or .1)*.95,1.1),4)] for i in S}
    return kl,lan,lega
def skor(i,mode):
    z=zipfile.ZipFile(io.BytesIO(get(f'{B}/{i}/vga_wide_intrinsics.zip'))); t0=min(float(n.rsplit('_',1)[1][:-7]) for n in z.namelist() if n.endswith('.pincam')); tr=np.loadtxt(io.BytesIO(get(f'{B}/{i}/lowres_wide.traj')))
    f=P+f'tmp/f{i}_{os.getpid()}.ply'; open(f,'wb').write(get(f'{B}/{i}/{i}_3dod_mesh.ply')); V=baca(f); os.remove(f); kl,lan,lega=geometri(V,T[i][0]); C=[]
    def pr(Q,A,t):
        c=(A@np.asarray(Q).T).T+t; zc=np.where(c[:,2]>.05,c[:,2],np.nan); return FX*c[:,0]/zc+CX,FX*c[:,1]/zc+CY,zc
    dalam=lambda u,w:(u>12)&(u<628)&(w>12)&(w<468)
    for row in tr:
        A=R(row[1:4]); t=row[4:7]; u,w,zc=pr(kl,A,t); a=np.nan_to_num(dalam(u,w)).mean(); L={s:np.nan_to_num(dalam(*pr(lan[s],A,t)[:2])).mean() for s in lan}; jr=np.nanmean(zc)
        if not(.8<jr<3) or a<.99: continue
        C.append((L[lega]*1.5+L[-lega]-abs(jr-1.7)*.1 if mode=='jelas' else -L[lega]*2+a-abs(jr-1.5)*.1,row,L,jr))
    C.sort(key=lambda c:-c[0]); best=None
    for sc,row,L,jr in C[::max(1,len(C)//400)][:14] if mode=='jelas' else C[:6]:
        A=R(row[1:4]); t=row[4:7]; u,w,zc=pr(V,A,t); g=np.isfinite(zc)&(u>0)&(u<640)&(w>0)&(w<480); D=np.full((48,64),99.); np.minimum.at(D,((w[g]//10).astype(int),(u[g]//10).astype(int)),zc[g])
        def lihat(Q):
            uu,ww,zz=pr(Q,A,t); r=[]
            for a,b,c in zip(uu,ww,zz):
                if not np.isfinite(c) or not dalam(a,b): r.append(0); continue
                r.append(float(D[int(b//10),int(a//10)]>c-.18))
            return float(np.mean(r))
        vk,vl,vo=lihat(kl),lihat(lan[lega]),lihat(lan[-lega]); v=vk+1.5*vl+.7*vo if mode=='jelas' else vk-1.5*vl
        if best is None or v>best['v']: best=dict(v=v,id=i,t=float(row[0]-t0),kloset=vk,lega=vl,sempit=vo,jarak=float(jr))
    return best
def kerja(a):
    v,ids,sp,mode=a; bs=[]
    for i in ids[:3]:
        try: b=skor(i,mode); b and bs.append(b)
        except Exception as e: pass
    if not bs: return dict(tempat=v,samping=sp,mode=mode,ok=False)
    b=max(bs,key=lambda b:b['v']); ok=(b['kloset']>=.65 and b['lega']>=.75) if mode=='jelas' else (b['kloset']>=.65 and b['lega']<=.25)
    if ok:
        i=b['id']; g=U+f'foto/{v}.jpg'; subprocess.run(['timeout','40','ffmpeg','-loglevel','quiet','-y','-ss',f"{b['t']:.3f}",'-i',f'{B}/{i}/{i}.mov','-frames:v','1',g],env=os.environ); ok=os.path.exists(g) and os.path.getsize(g)>20000
    return dict(tempat=v,samping=sp,mode=mode,ok=ok,**b)
def kelompok():
    G=defaultdict(list)
    for l in open(P+'ukuran_train.jsonl'):
        d=json.loads(l); G[d['visit']].append(d)
    K={'sempit':[],'sedang':[],'lega':[],'lain':[]}; al=[]
    for v,g in sorted(G.items()):
        a=[x['samp_luas']*100 for x in g if x['samp_luas'] is not None]
        if a: al.append(float(np.median(a)))
        if len(a)<2: continue
        m=float(np.median(a)); k='sempit' if m<=40 and max(a)-min(a)<=10 else 'sedang' if min(a)>=60 and max(a)<=95 else 'lega' if min(a)>=110 else 'lain'; K[k].append((v,[x['id'] for x in g],m))
    r=random.Random(77); [r.shuffle(K[k]) for k in K]; return K,al,len(G)
if __name__=='__main__':
    K,al,n=kelompok(); print('tempat',n,{k:len(x) for k,x in K.items()},'kuartil',np.percentile(al,[0,25,50,75,100]).round(),'>=55:',sum(x>=55 for x in al),'>=100:',sum(x>=100 for x in al),'dari',len(al))
    if len(sys.argv)>1:
        k,mu,ak,mode=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        with ProcessPoolExecutor(4) as ex, open(U+'pilihan.jsonl','a') as w:
            for h in ex.map(kerja,[(*x,mode) for x in K[k][mu:ak]]): h['kelompok']=k; w.write(json.dumps(h)+'\n'); w.flush(); print(k,h['tempat'],round(h['samping']),h['ok'],[round(h.get(q,0),2) for q in('kloset','lega','sempit')],flush=True)
