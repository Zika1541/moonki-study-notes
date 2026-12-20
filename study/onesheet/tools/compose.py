import json,sys,os,glob,html
from PIL import Image
d,title,meta,hannun,out=sys.argv[1:6]
caps=json.load(open(d+'/caps.json'))
tiles=[]
for i,f in enumerate(sorted(glob.glob(d+'/s*.png'))):
    im=Image.open(f).convert('RGB'); bg=im.getpixel((2,2))
    # crop empty bottom/right: find bbox of pixels differing from bg
    from PIL import ImageChops
    diff=ImageChops.difference(im,Image.new('RGB',im.size,bg)).convert('L').point(lambda v:255 if v>18 else 0)
    bb=diff.getbbox() or (0,0)+im.size
    pad=24; im=im.crop((0,max(0,bb[1]-pad),im.size[0],min(im.size[1],bb[3]+pad)))
    p=f.replace('.png','c.png'); im.save(p); tiles.append(p)
e=html.escape
cells=''.join(f'<div class="t{" aha" if i==len(tiles)-1 else ""}"><img src="file://{p}"><p><b class="n">{i+1}</b> {e(caps[i])}</p></div>' for i,p in enumerate(tiles))
page=f'''<!doctype html><meta charset=utf-8><style>
body{{margin:0;background:#0b0f17;color:#e8ebf1;font-family:'Noto Sans KR','Apple SD Gothic Neo',sans-serif;width:1100px}}
header{{padding:36px 40px 20px}} .m{{color:#8a92a3;font-size:18px}} h1{{font-size:26px;margin:6px 0 14px;font-weight:600}}
.h{{font-size:40px;font-weight:800;line-height:1.25}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:18px;padding:16px 40px 40px;align-items:start}}
.t{{background:#121826;border:1px solid #232b3b;border-radius:12px;padding:14px 14px 4px;position:relative}}
.t img{{width:100%;display:block;border-radius:6px}} .t p{{font-size:19px;line-height:1.45;margin:10px 4px 12px}}
.n{{color:#c792ea;font-weight:800;margin-right:4px}}
.aha{{grid-column:1/-1;border:2px solid #c792ea}} .aha img{{width:60%;margin:0 auto}} .aha p{{font-size:24px;font-weight:700;text-align:center}}
</style><header><div class=m>{e(meta)}</div><h1>{e(title)}</h1><div class=h>{e(hannun)}</div></header><div class=g>{cells}</div>'''
open(d+'/sheet.html','w').write(page)
