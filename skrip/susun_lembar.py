import json,random,os,sys; sys.path.insert(0,'skrip')
from gambar3 import U,foto,denah
from PIL import ImageDraw,ImageFont
O='lembar-cek/'; H=[h for h in map(json.loads,open(U+'pilihan.jsonl')) if h['ok']]; r=random.Random(304); r.shuffle(H); H.sort(key=lambda h:not 40<=h['kunci']<80)  # yang mepet batas di depan
put={0:lambda u,v:(u,v),1:lambda u,v:(v,1-u),2:lambda u,v:(1-u,1-v),3:lambda u,v:(1-v,u)}
def ttk(g,p): return [[round(c,4) for c in put[p](*q)] for q in g if q]
def satu(h,n):
    F=[]
    for k,f in enumerate(h['foto'][:2]):
        nm=f'k{n:02d}_{k}.jpg'; foto(f,False,1000).save(O+'foto/'+nm,quality=78,optimize=True); p=f['putar']; hj,mr=f['hijau'],f['merah']; a=[q for g in(hj[0],hj[1],mr[0],hj[2]) for q in g]; b=[q for g in mr for q in g]
        F.append(dict(f=nm,h=ttk(a,p) if all(a) else None,m=ttk(b,p) if all(b) else None,l=[dict(w=0,p=ttk(g,p)) for g in hj if sum(q is not None for q in g)>1]+[dict(w=1,p=ttk(g,p)) for g in mr if sum(q is not None for q in g)>1]))
    im=denah(h); d=ImageDraw.Draw(im); ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22); x=(0+1.5)/.02*4; y=(-h['panjang']/2+.9)/.02*4-34; d.rectangle([x-48,y-2,x+48,y+28],fill=(255,255,255)); d.text((x-42,y),'kloset',fill=(20,50,170),font=ft) ; nd=f'k{n:02d}_d.png'; im.convert('P',palette=1,colors=32).save(O+'foto/'+nd,optimize=True)
    return dict(tempat=h['tempat'],cm=round(h['kunci'],1),foto=F,denah=nd)
if __name__=='__main__':
    for f in os.listdir(O+'foto'): os.remove(O+'foto/'+f)
    B=[satu(h,n) for n,h in enumerate(H,1)]; ul=r.sample(range(len(B)-16),6); D=list(B)
    for j in sorted(ul,reverse=True): D.insert(min(len(D),j+r.randint(16,28)),B[j])
    D=[dict(id=f'b{n:02d}',**b) for n,b in enumerate(D,1)]; json.dump(D,open(O+'data.json','w'),separators=(',',':')); json.dump({d['id']:dict(tempat=d['tempat'],cm=d['cm']) for d in D},open(U+'peta_lembar.json','w'))
    k=[b['cm'] for b in B]; print('kamar mandi',len(B),'butir',len(D),'| <45',sum(x<45 for x in k),'45-75',sum(45<=x<75 for x in k),'>=75',sum(x>=75 for x in k),'| berkas',len(os.listdir(O+'foto')),'MB',round(sum(os.path.getsize(O+'foto/'+f) for f in os.listdir(O+'foto'))/1e6,1),'data KB',os.path.getsize(O+'data.json')//1000)
