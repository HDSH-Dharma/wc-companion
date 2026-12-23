"""Ruang bebas kiri/kanan/depan kloset dari mesh ARKit. Kotak kloset: x,y,z,sudut,sx,sy,sz (meter)."""
import sys,json,math,re
import numpy as np
TEPI=.08  # abaikan 8 cm pertama: bibir kloset dan derau mesh
def baca(p):
    f=open(p,'rb'); h=b''
    while not h.endswith(b'end_header\n'): h+=f.readline()
    n=int(re.search(rb'element vertex (\d+)',h)[1]); props=re.findall(rb'property (\w+) (\w+)\n',h.split(b'element face')[0])
    T={b'float':'<f4',b'double':'<f8',b'uchar':'u1',b'uint8':'u1',b'float32':'<f4',b'int':'<i4'}
    a=np.frombuffer(f.read(),dtype=[(q[1].decode(),T[q[0]]) for q in props],count=n)
    return np.c_[a['x'],a['y'],a['z']].astype(float)
def ukur(V,b,minimal=25):
    x,y,z,a,sx,sy,sz=b; lantai=z-sz/2
    ex=np.array([math.cos(a),math.sin(a)]); ey=np.array([-math.sin(a),math.cos(a)])
    if sx>=sy: maju,samp,L,W=ex,ey,sx,sy
    else: maju,samp,L,W=ey,ex,sy,sx
    d=V[:,:2]-[x,y]; m=d@maju; s=d@samp; h=V[:,2]-lantai; k=(h>.10)&(h<1.0)
    def jarak(u,v,U,Vv):  # jarak pertama yang cukup padat titik, dalam lorong selebar badan kloset
        q=np.sort(u[k&(abs(v)<Vv/2*.9)&(u>U/2+TEPI)]); return None if len(q)<minimal else float(q[minimal-1]-U/2)
    dep={n:jarak(sg*m,s,L,W) for n,sg in(('a',1),('b',-1))}
    dA,dB=(dep['a'] or 9),(dep['b'] or 9)
    # belakang = ujung yang menempel dinding/tangki (jarak terkecil, atau tertutup titik dekat <20 cm)
    def dekat(u): return int((k&(abs(s)<W/2*.9)&(u>L/2-.12)&(u<L/2+.12)).sum())
    sg=1 if dekat(m)<dekat(-m) else -1; f=sg*m
    def samping(u):
        q=np.sort(u[k&(f>-L/2+.20)&(f<L/2)&(u>W/2+TEPI)]); return None if len(q)<minimal else float(q[minimal-1]-W/2)
    kiri,kanan=samping(s),samping(-s); ada=[v for v in(kiri,kanan) if v is not None]
    return dict(depan=dep['a'] if sg==1 else dep['b'],samp_luas=max(ada) if len(ada)==2 else None,samp_sempit=min(ada) if ada else None,lebar=W,panjang=L)
if __name__=='__main__':
    P='data/'; T=json.load(open(P+'kloset_semua.json'))
    for i in sys.argv[1:]:
        V=baca(P+f'contoh/{i}.ply')
        for b in T[i]: print(i,{k:(round(v*100) if isinstance(v,float) else v) for k,v in ukur(V,b).items()})
