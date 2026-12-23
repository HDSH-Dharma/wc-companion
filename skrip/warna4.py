# Ciri warna lantai dan dinding di sekitar kloset, maks 2 rekaman per kamar mandi
import sys,re; sys.path.insert(0,'skrip')
from tempat_berdiri import *
from collections import defaultdict
import colorsys
def baca_warna(p):
    f=open(p,'rb'); h=b''
    while not h.endswith(b'end_header\n'): h+=f.readline()
    n=int(re.search(rb'element vertex (\d+)',h)[1]); props=re.findall(rb'property (\w+) (\w+)\n',h.split(b'element face')[0]); Tp={b'float':'<f4',b'double':'<f8',b'uchar':'u1',b'uint8':'u1',b'float32':'<f4',b'int':'<i4'}
    a=np.frombuffer(f.read(),dtype=[(q[1].decode(),Tp[q[0]]) for q in props],count=n); return np.c_[a['x'],a['y'],a['z']].astype(float),np.c_[a['red'],a['green'],a['blue']].astype(float)
def ciri(C):
    if len(C)<200: return np.zeros(216,'float32')
    s=C.sum(1,keepdims=True)+1e-6; t=C/s; L=s[:,0]/765; L=L/np.median(L); q=np.c_[t[:,0]*2.2-.25,t[:,2]*2.2-.25,L/2]; H,_=np.histogramdd(np.clip(q,0,.999),bins=[6,6,6],range=[(0,1)]*3); v=np.sqrt(H.ravel()/H.sum()); return v.astype('float32')
def satu8(a):
    i,v,s=a; p=P+f'tmp/w{i}.ply'
    try:
        open(p,'wb').write(get(f'{ROOT}/{s}/{i}/{i}_3dod_mesh.ply')); V,C=baca_warna(p); x,y,z,_,sx,sy,sz=T[i][0]; r=np.hypot(V[:,0]-x,V[:,1]-y); h=V[:,2]-(z-sz/2); lt=ciri(C[(r<1.6)&(abs(h)<.06)]); dd=ciri(C[(r<2)&(h>.5)&(h<1.8)]); o=np.r_[lt,dd]
    except Exception as e: o=None
    if os.path.exists(p): os.remove(p)
    return i,v,o
if __name__=='__main__':
    G=defaultdict(list)
    for r in csv.DictReader(open(P+'meta_raw.csv')):
        if r['visit_id']!='NA' and len(T.get(r['video_id'],[]))==1: G[('t' if r['fold']=='Training' else 'v')+r['visit_id']].append((r['video_id'],('t' if r['fold']=='Training' else 'v')+r['visit_id'],r['fold']))
    L=[x for g in G.values() for x in g[:2]]; O={}
    with ProcessPoolExecutor(8) as ex:
        for i,v,o in ex.map(satu8,L,chunksize=4):
            if o is not None: O[v+'|'+i]=o
    np.savez_compressed(P+'uji4/warna.npz',**O); print('selesai',len(L),len(O))
