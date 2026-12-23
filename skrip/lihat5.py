# Uji 5: foto tegak + kotak hijau (area 60 cm), untuk dilihat mata dan untuk lembar cek
import json,sys; sys.path.insert(0,'skrip')
import gambar3
from PIL import Image,ImageDraw
from susun_lembar import put
U='data/uji5/'
def tegak(h,maks=1000): gambar3.U=U; return gambar3.foto(dict(berkas=h['berkas'],putar=h['putar']),False,maks)
def titik(h): return [[put[h['putar']](*q) for q in g if q] for g in h['tepi']]
def bergaris(h,maks=1000):
    im=tegak(h,maks); W,H=im.size; lap=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(lap); q=[(a*W,b*H) for g in titik(h) for a,b in g]
    if all(p for g in h['tepi'] for p in g): d.polygon(q,fill=(0,214,143,70))
    im=Image.alpha_composite(im.convert('RGBA'),lap).convert('RGB'); d=ImageDraw.Draw(im)
    for g in titik(h):
        if len(g)>1: d.line([(a*W,b*H) for a,b in g],fill=(255,255,255),width=7); d.line([(a*W,b*H) for a,b in g],fill=(0,200,130),width=4)
    return im
if __name__=='__main__':
    H=[h for h in map(json.loads,open(U+'bingkai.jsonl')) if h['ok'] and h['kloset']>=.5 and h['lantai']>=.65]; J=sys.argv[1]; H=[h for h in H if h['jenis']==J][:24]; k=6; M=Image.new('RGB',(k*330,((len(H)-1)//k+1)*350),'white'); d=ImageDraw.Draw(M)
    for n,h in enumerate(H):
        im=bergaris(h,640); im.thumbnail((322,326)); x,y=(n%k)*330,(n//k)*350; M.paste(im,(x,y+20)); d.text((x+4,y+4),f"{h['tempat']} gerak {h['gerak']:.2f}",fill='black')
    M.save(f'data/uji5/u5_{J}.png'); print(J,len(H))
