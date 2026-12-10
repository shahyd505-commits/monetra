import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONT='/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
def make(size, safe, rounded=False, text=True):
    S=2048
    # gradient background
    top=(141,178,234); bot=(72,118,204)
    bg=Image.new('RGB',(S,S))
    d=ImageDraw.Draw(bg)
    for y in range(S):
        t=y/(S-1); d.line([(0,y),(S,y)],fill=tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3)))
    bg=bg.convert('RGBA')
    k=S*safe  # content box size
    cx=S/2; cy=S/2-(k*0.09 if text else 0)
    # wallet layer
    L=Image.new('RGBA',(S,S),(0,0,0,0)); w=ImageDraw.Draw(L)
    W=k*0.62; H=k*0.52
    x0=cx-W/2; y0=cy-H/2
    w.rounded_rectangle([x0,y0,x0+W,y0+H],radius=W*0.13,fill=(245,249,255,255))
    # clasp
    cw=W*0.34; ch=H*0.36; cx0=x0+W-cw*0.62; cy0=y0+H*0.30
    # clasp shadow
    w.rounded_rectangle([cx0-6,cy0+10,cx0+cw-6,cy0+ch+10],radius=ch*0.3,fill=(200,215,240,255))
    w.rounded_rectangle([cx0,cy0,cx0+cw,cy0+ch],radius=ch*0.3,fill=(236,243,255,255))
    r=ch*0.13; dx=cx0+cw*0.32; dy=cy0+ch/2
    w.ellipse([dx-r,dy-r,dx+r,dy+r],fill=(64,105,186,255))
    # chart
    blue=(49,87,168,255); lw=max(4,int(W*0.03))
    gx=x0+W*0.13; gy=y0+H*0.72; gw=W*0.42; gh=H*0.42
    w.line([(gx,gy),(gx+gw,gy)],fill=blue,width=lw); 
    for (bx,bh) in [(0.08,0.18),(0.3,0.38),(0.52,0.62),(0.74,0.46),(0.94,0.72)]:
        X=gx+gw*bx; w.line([(X,gy),(X,gy-gh*bh)],fill=blue,width=lw)
    pts=[(gx-gw*0.04,gy-gh*0.45),(gx+gw*0.3,gy-gh*0.72),(gx+gw*0.62,gy-gh*0.55),(gx+gw*1.04,gy-gh*1.0)]
    w.line(pts,fill=blue,width=lw,joint='curve')
    for p in (pts[0],pts[-1]): w.ellipse([p[0]-lw/2,p[1]-lw/2,p[0]+lw/2,p[1]+lw/2],fill=blue)
    L=L.rotate(8,resample=Image.BICUBIC,center=(cx,cy))
    # shadow
    a=L.split()[3]
    sh=Image.new('RGBA',(S,S),(30,60,130,0)); sh.putalpha(a.point(lambda v:int(v*0.35)))
    sh=sh.transform((S,S),Image.AFFINE,(1,0,0,0,1,-S*0.018)).filter(ImageFilter.GaussianBlur(S*0.02))
    bg=Image.alpha_composite(bg,sh); bg=Image.alpha_composite(bg,L)
    if text:
        d=ImageDraw.Draw(bg)
        f=ImageFont.truetype(FONT,int(k*0.15))
        t='Monetra'; bb=d.textbbox((0,0),t,font=f)
        d.text((cx-(bb[2]-bb[0])/2-bb[0], cy+H/2+k*0.13-bb[1]),t,font=f,fill=(255,255,255,255))
    im=bg.resize((size,size),Image.LANCZOS)
    if rounded:
        m=Image.new('L',(size*4,size*4),0); ImageDraw.Draw(m).rounded_rectangle([0,0,size*4-1,size*4-1],radius=int(size*4*.22),fill=255)
        im.putalpha(m.resize((size,size),Image.LANCZOS))
    return im
out=sys.argv[1]
make(512,0.86).save(out+'/icon-512.png')
make(192,0.86).save(out+'/icon-192.png')
make(512,0.72).save(out+'/maskable-512.png')
make(180,0.86).convert('RGB').save(out+'/apple-touch-icon.png')
make(64,0.95,rounded=True,text=False).save(out+'/favicon.png')
