import sys; sys.path.insert(0,'skrip')
from pilih_foto3 import *
import pilih_foto4 as p4
JD,LB=.50,.05
def berdiri(V,b):
    x,y,z,a,sx,sy,sz=b; fl=z-sz/2; ex=np.array([math.cos(a),math.sin(a)]); ey=np.array([-math.sin(a),math.cos(a)]); f,s,L,W=(ex,ey,sx,sy) if sx>=sy else (ey,ex,sy,sx)
    d=V[:,:2]-[x,y]; m=d@f; n=d@s; h=V[:,2]-fl; k=(h>.1)&(h<1); de=lambda u:int((k&(abs(n)<W/2*.9)&(u>L/2-.12)&(u<L/2+.12)).sum()); sg=1 if de(m)<de(-m) else -1; ff=sg*m
    a0,a1=-L/2+.20,L/2+.30; nb=int(round((a1-a0)/LB)); w=int(round(JD/LB)); O={}
    for g in(1,-1):
        u=g*n; J=[]
        for i in range(nb):
            q=np.sort(u[k&(ff>=a0+i*LB)&(ff<a0+(i+1)*LB)&(u>W/2+TEPI)]); J.append(float(q[4]-W/2) if len(q)>=5 else 9.)
        C=[(min(J[i:i+w]),i) for i in range(nb-w+1)]; D,i=max(C,key=lambda c:(round(c[0],2),-c[1])); O[g]=(D,a0+i*LB,a0+(i+w)*LB,J)
    q=lambda mm,nn,hh:np.append(np.array([x,y])+f*sg*mm+s*nn,fl+hh); return O,q,L,W
def kerja5(a):
    v,md,sb,ids,pose=a; B=f"{ROOT}/{'Training' if v[0]=='t' else 'Validation'}"
    try:
        if pose is None: r=p4.satu((v,md,sb,ids)); pose=dict(id=r['id'],pose=r['pose'],kam=r['kam'],putar=r['foto'][0]['putar'],berkas=r['foto'][0]['berkas'])
        i=pose['id']; p=P+f'tmp/h{i}_{os.getpid()}.ply'; open(p,'wb').write(get(f'{B}/{i}/{i}_3dod_mesh.ply')); V=baca(p); os.remove(p); O,q,L,W=berdiri(V,T[i][0]); fx,cx,cy=pose['kam']; row=pose['pose']; A=R(row[1:4]); t=np.array(row[4:7])
        def garis(P0,P1):
            o=[]
            for s in np.linspace(0,1,13): c_=A@(P0+(P1-P0)*s)+t; o.append([float(fx*c_[0]/c_[2]+cx)/640,float(fx*c_[1]/c_[2]+cy)/480] if c_[2]>.15 else None)
            return o
        S=[]
        for g in sorted(O,key=lambda g:-O[g][0]):
            D,m0,m1,J=O[g]; Dg=min(D,1.5); n0,n1=g*W/2,g*(W/2+Dg); S.append(dict(cm=D*100,m0=m0,m1=m1,g=g,profil=[round(j*100) for j in J],garis=[garis(q(m0,n0,0),q(m1,n0,0)),garis(q(m1,n0,0),q(m1,n1,0)),garis(q(m1,n1,0),q(m0,n1,0)),garis(q(m0,n1,0),q(m0,n0,0))]))
        x,y=T[i][0][:2]; g=S[0]['g']; f=q(1,0,0)[:2]-q(0,0,0)[:2]; s=(q(0,1,0)[:2]-q(0,0,0)[:2])*g; d=V[:,:2]-[x,y]; h=V[:,2]-q(0,0,0)[2]; k=(h>.1)&(h<1); X,Y=(d[k]@s),(d[k]@f); H,_,_=np.histogram2d(Y,X,bins=[np.arange(-.9,2.11,.02),np.arange(-1.5,2.51,.02)]); np.save(U3+f'foto/{v}_n.npy',H.astype('uint16'))
        return dict(tempat=v,ok=True,lebar=W,panjang=L,sisi=S,**pose)
    except Exception as e: return dict(tempat=v,ok=False,galat=repr(e)[:100])
if __name__=='__main__':
    O=json.load(open(U3+'sisi.json')); buang=('kaca','sama dengan','tidak bisa dinilai','di luar foto'); L=[]
    D={h['tempat']:h for h in map(json.loads,open(U3+'dua_sisi.jsonl')) if h['ok']}
    for x in sampel():
        if x[0] in O and not any(b in O[x[0]]['status'] for b in buang):
            h=D.get(x[0]); L.append((*x,dict(id=h['id'],pose=h['pose'],kam=h['kam'],putar=h['foto'][0]['putar'],berkas=h['foto'][0]['berkas']) if h else None))
    L.sort(key=lambda x:x[4] is None); print('calon',len(L),flush=True)
    with ProcessPoolExecutor(5) as ex, open(U3+'berdiri.jsonl','w') as w:
        for h in ex.map(kerja5,L): w.write(json.dumps(h)+'\n'); w.flush(); print(h['tempat'],h['ok'],round(O[h['tempat']]['cm']),'->',[round(s['cm']) for s in h.get('sisi',[])],h.get('galat',''),O[h['tempat']]['status'][:28],flush=True)
    print('selesai',flush=True)
