import json,re,numpy as np
from collections import defaultdict
U='data/uji4/'; Z=np.load(U+'warna.npz'); K=list(Z.keys()); V=[k.split('|')[0] for k in K]; F=np.stack([Z[k] for k in K]); a,b=F[:,:216],F[:,216:]; S=np.minimum(a@a.T,b@b.T); vs=sorted(set(V)); no={v:i for i,v in enumerate(vs)}; ix=np.array([no[v] for v in V]); M=np.zeros((len(vs),len(vs)))
for i in range(len(vs)): np.maximum.at(M[i],ix,S[ix==i].max(0))
M=np.maximum(M,M.T); sama=[S[p,q] for p in range(len(V)) for q in range(p+1,len(V)) if ix[p]==ix[q]]; tri=np.triu_indices(len(vs),1); beda=M[tri]; print('ruangan sama 5/25/50',np.percentile(sama,[5,25,50]).round(3),'| beda 50/95/99/99.9',np.percentile(beda,[50,95,99,99.9]).round(3))
for x in(('t423956','t423964'),('t434869','t434872')): print(x,round(float(M[no[x[0]],no[x[1]]]),3))
n=lambda v:int(v[1:]); D=np.array([abs(n(vs[i])-n(vs[j])) for i,j in zip(*tri)])
for bt in(.80,.85,.90,.93): print(bt,'dekat nomor (<=40)',int(((beda>=bt)&(D<=40)).sum()),'dari',int((D<=40).sum()),'| semua',int((beda>=bt).sum()))
P=sorted([(float(M[i,j]),vs[i],vs[j]) for i,j,d in zip(*tri,D) if d<=40],reverse=True); json.dump(P,open(U+'calon_kembar.json','w')); print([(round(s,2),x,y) for s,x,y in P[:40]])
