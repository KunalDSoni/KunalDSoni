from PIL import Image, ImageDraw, ImageChops
import math
#!/usr/bin/env python3
"""Turn assets/tools/* (mixed PNG/SVG logos) into uniform rounded tiles in assets/tiles/.

Each logo is rasterised by headless Chrome, trimmed to its visible ink, sized by
optical area (so wide and tall marks feel the same weight) and centred on a white
rounded tile. Logos that are already a coloured square fill the tile edge to edge.
Run locally:  python3 scripts/build_tiles.py   (needs Pillow and google-chrome)
"""
import os, subprocess, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
TOOLS, OUT = ROOT / "assets/tools", ROOT / "assets/tiles"
OUT.mkdir(exist_ok=True)
names = sorted(os.listdir(TOOLS))
tmp = Path(tempfile.mkdtemp())
cells = "".join(f'<img src="{TOOLS/n}" style="position:absolute;left:{(i%10)*256}px;top:{(i//10)*256}px;width:256px;height:256px;object-fit:contain">' for i, n in enumerate(names))
(tmp/"s.html").write_text(f'<html><body style="margin:0;background:transparent">{cells}</body></html>')
rows = (len(names)+9)//10
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--hide-scrollbars","--default-background-color=00000000",
                "--force-device-scale-factor=1",f"--window-size=2560,{rows*256}",f"--screenshot={tmp/'s.png'}",f"file://{tmp/'s.html'}"],
               check=True, capture_output=True)
sheet=Image.open(tmp/'s.png').convert('RGBA')

S=256; T=96; K=4; TT=T*K
R=int(TT*0.235)
BG=(255,255,255,255); BORDER=(208,215,222,255)
def ink_mask(im):
    px=im.load(); w,h=im.size
    m=Image.new('L',im.size,0); mp=m.load()
    for y in range(h):
        for x in range(w):
            r,g,b,a=px[x,y]
            if a>24 and not (r>243 and g>243 and b>243): mp[x,y]=255
    return m
report=[]
for i,n in enumerate(names):
    x=(i%10)*S;y=(i//10)*S
    ic=sheet.crop((x,y,x+S,y+S))
    m=ink_mask(ic); bb=m.getbbox()
    # full-bleed: ink covers >88% of its bbox area and bbox nearly full size, corners coloured
    cov=sum(1 for v in m.crop(bb).getdata() if v)/((bb[2]-bb[0])*(bb[3]-bb[1]))
    bw,bh=bb[2]-bb[0],bb[3]-bb[1]
    cs=[ic.getpixel(p) for p in [(bb[0]+14,bb[1]+14),(bb[2]-15,bb[1]+14),(bb[0]+14,bb[3]-15),(bb[2]-15,bb[3]-15)]]; corner_col=all(c[3]>200 and not (c[0]>240 and c[1]>240 and c[2]>240) for c in cs)
    full = n in ("selenium.png",) or (cov>0.9 or (cov>0.8 and corner_col)) and bw>0.85*S and bh>0.85*S
    tile=Image.new('RGBA',(TT,TT),(0,0,0,0))
    shape=Image.new('L',(TT,TT),0)
    ImageDraw.Draw(shape).rounded_rectangle((0,0,TT-1,TT-1),R,fill=255)
    if full:
        art=ic.crop(bb).resize((TT,TT),Image.LANCZOS)
        tile.paste(art,(0,0),ImageChops.multiply(shape,art.split()[3]))
        ring=Image.new('RGBA',(TT,TT),(0,0,0,0)); rd=ImageDraw.Draw(ring)
        bwid=int(1.25*K)
        rd.rounded_rectangle((0,0,TT-1,TT-1),R,outline=(208,215,222,150),width=bwid)
        tile.alpha_composite(ring)
    else:
        d=ImageDraw.Draw(tile)
        d.rounded_rectangle((0,0,TT-1,TT-1),R,fill=BORDER)
        bwid=int(1.25*K)
        d.rounded_rectangle((bwid,bwid,TT-1-bwid,TT-1-bwid),R-bwid,fill=BG)
        art=ic.crop(bb)
        # optical size: equal visual area, capped by max extent
        side=math.sqrt(bw*bh)
        s=min(0.56*TT/side, 0.70*TT/max(bw,bh))
        nw,nh=max(1,round(bw*s)),max(1,round(bh*s))
        art=art.resize((nw,nh),Image.LANCZOS)
        tile.alpha_composite(art,((TT-nw)//2,(TT-nh)//2))
        tile.putalpha(ImageChops.multiply(tile.split()[3],shape))
    out=tile.resize((T,T),Image.LANCZOS)
    out.save(f'{OUT}/{n.rsplit(".",1)[0]}.png',optimize=True)
    report.append((n,'FULL' if full else '',round(cov,2)))
print(f'{len(report)} tiles -> {OUT}')
