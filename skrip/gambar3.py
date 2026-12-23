# Gambar garis ukur di foto (tegak) + denah, simpan sebagai JPG kecil
import json,sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFont
U='data/uji3/'; HJ,MR=(0,214,143),(255,45,85)
FT=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
def tegak(im,p): return {0:im,1:im.transpose(Image.ROTATE_90),2:im.transpose(Image.ROTATE_180),3:im.transpose(Image.ROTATE_270)}[p]
def foto(f,garis=True,maks=1000):
    im=Image.open(U+'foto/'+f['berkas']).convert('RGB'); im.thumbnail((1200,1200)); W,H=im.size
    if garis:
        lap=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(lap); q=[p for g in(f['hijau'][0],f['hijau'][1],f['merah'][0],f['hijau'][2]) for p in g]
        if all(q): d.polygon([(a*W,b*H) for a,b in q],fill=(*HJ,60))
        if all(p for g in f['merah'] for p in g): d.polygon([(a*W,b*H) for g in f['merah'] for a,b in g],fill=(*MR,70))
        im=Image.alpha_composite(im.convert('RGBA'),lap).convert('RGB'); d=ImageDraw.Draw(im)
        for warna,G,l in((HJ,f['hijau'],5),(MR,f['merah'],7)):
            for g in G:
                for p,r in zip(g,g[1:]):
                    if p and r: d.line([(p[0]*W,p[1]*H),(r[0]*W,r[1]*H)],fill=(255,255,255),width=l+4)
                for p,r in zip(g,g[1:]):
                    if p and r: d.line([(p[0]*W,p[1]*H),(r[0]*W,r[1]*H)],fill=warna,width=l)
    im=tegak(im,f['putar']); im.thumbnail((maks,maks)); return im
def denah(h):
    A=np.load(U+f"foto/{h['tempat']}.npy").astype(float); s=4; im=Image.fromarray((255-np.clip(A*45,0,200)).astype('uint8')).resize((A.shape[1]*s,A.shape[0]*s),Image.NEAREST).convert('RGB'); d=ImageDraw.Draw(im,'RGBA'); X=lambda x:(x+1.5)/.02*s; Y=lambda y:(y+.9)/.02*s; W,L,D=h['lebar'],h['panjang'],h['kunci']/100
    d.rounded_rectangle([X(-W/2),Y(-L/2),X(W/2),Y(L/2)],radius=26,fill=(40,90,220,90),outline=(40,90,220),width=5)
    x2=min(W/2+D,2.45); d.rectangle([X(W/2),Y(-L/2+.2),X(x2),Y(L/2+.3)],fill=(*HJ,70),outline=(*HJ,255),width=4)
    if W/2+D<2.45: d.line([X(x2),Y(-L/2+.2),X(x2),Y(L/2+.3)],fill=MR,width=9)
    x0=im.width-240; y0=im.height-40; d.line([x0,y0,x0+200,y0],fill=(0,0,0),width=6); d.text((x0+60,y0-36),'1 m',fill=(0,0,0),font=FT); return im
if __name__=='__main__':
    H=[json.loads(l) for l in open(U+'pilihan.jsonl')]; H=[h for h in H if h['ok']]; a,b=int(sys.argv[1]),int(sys.argv[2]); J=H[a:b]; C=Image.new('RGB',(3*400*2,((len(J)+1)//2)*330),'white'); d=ImageDraw.Draw(C)
    for n,h in enumerate(J):
        x,y=n%2*1200,n//2*330
        for k,im in enumerate([foto(f) for f in h['foto'][:2]]+[denah(h)]): im.thumbnail((390,300)); C.paste(im,(x+k*400,y))
        d.text((x+4,y+302),f"{h['tempat']} kunci {h['kunci']:.0f} tengah {h['md']:.0f}",fill='red',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18))
    C.save(U+'cek.png'); print(len(H),C.size)
