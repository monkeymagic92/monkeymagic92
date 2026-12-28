import random,math
from px import *
def room(night):
    P=dict(wall='#2b2350',wall2='#322959',base='#1d1838',floor='#4a2f3f',floor2='#5a3a48',frame='#7a5638',frame2='#5e4029',
      sky=['#141237','#1d1a4b','#2a2463','#3d2f7a','#5b3c8a'],cityA='#0f0d2a',cityB='#1a1740',lit='#ffd36b',desk='#a86b3f',desk2='#8a5432',desk3='#6d4027',neon='#ff7ac8',curt='#6a3f7d',curt2='#7d4c92',rug='#7b3f6b',rug2='#94507f',txt='#8b80c9') if night else \
      dict(wall='#f6dfc0',wall2='#f9e6cc',base='#d9b48c',floor='#c98f62',floor2='#d69d70',frame='#ffffff',frame2='#e4d6c6',
      sky=['#6cc3f0','#7fcdf4','#95d8f7','#aee3fa','#cbeffc'],cityA='#7fb2cf',cityB='#9cc7dd',lit='#e9f7ff',desk='#c98550',desk2='#ad6d3e',desk3='#8f5730',neon='#e8559f',curt='#f2a7a0',curt2='#f7bcb4',rug='#e98f7d',rug2='#f2a893',txt='#c79f77')
    rnd=random.Random(7); s=B(); out=[]
    # wall
    s.r(0,0,240,74,P['wall'])
    for x in range(0,240,16): s.r(x,0,8,74,P['wall2'])
    s.r(0,72,240,3,P['base']); s.r(0,75,240,17,P['floor'])
    for y in (79,84,89): s.r(0,y,240,1,P['floor2'])
    for i,y in enumerate((75,80,85)):
        for x in range(10+i*13,240,42): s.r(x,y,1,4,P['floor2'])
    # window
    wx,wy,ww,wh=16,15,62,40
    s.r(wx-2,wy-2,ww+4,wh+4,P['frame']); s.r(wx-4,wy+wh+2,ww+8,2,P['frame2'])
    for j in range(wh): s.r(wx,wy+j,ww,1,P['sky'][min(4,j*5//wh)])
    if night:
        s.e(63,23,5,5,'#fff3c4'); s.e(65,21,4,4,P['sky'][0] ); 
        for _ in range(16): s.p(rnd.randrange(wx+1,wx+ww-1),rnd.randrange(wy+1,wy+22),'#cfc8ff')
    else:
        s.e(64,24,5,5,'#ffd84d')
    x=wx
    while x<wx+ww:
        w=min(rnd.choice((5,6,7,8)),wx+ww-x); h=rnd.randrange(8,19); s.r(x,wy+wh-h,w,h,P['cityB']); x+=w
    x=wx
    while x<wx+ww:
        w=min(rnd.choice((6,7,9)),wx+ww-x); h=rnd.randrange(5,14); s.r(x,wy+wh-h,w,h,P['cityA'])
        for j in range(wy+wh-h+2,wy+wh-1,3):
            for i in range(x+1,x+w-1,2):
                if rnd.random()<.45: s.p(i,j,P['lit'])
        x+=w
    # poster + clock + notes (right wall)
    s.r(180,17,18,22,'#1b1b2f' if night else '#fffaf0'); s.r(181,18,16,20,'#ffcf4a' if not night else '#e0a93a')
    s.s(183,21,["........bb..",".........yy.",".........yyy",".........yyy","........yyyo",".......yyyyo","......yyyyo.","b..yyyyyyo..","byyyyyyoo...",".ooooooo...."],{'y':'#fff06a','o':'#d99a1c','b':'#5b3b1e'})
    s.r(184,34,10,1,'#8a5a14'); s.r(186,36,6,1,'#8a5a14')
    for i,(x,y,c) in enumerate(((160,30,'#ff9fb2'),(166,28,'#8fe3c0'),(161,37,'#8cc8ff'),(168,35,'#ffe07a'))):
        s.r(x,y,5,5,c); s.r(x+1,y+1,3,1,'#00000033'); s.r(x+1,y+3,2,1,'#00000033')
    # bookshelf
    bx=202
    s.r(bx,24,34,52,P['desk3']); 
    for y in (26,39,52,65): s.r(bx+2,y,30,10 if y<65 else 9,'#241a2e' if night else '#7a4a2a')
    cols=['#e85d75','#ffb84d','#5cc9a7','#5aa9ff','#b98cff','#f4f1de','#ff8f5a','#3f7cac']
    for y,n in ((26,18),(39,30),(52,14)):
        x=bx+2
        while x<bx+2+n:
            w=rnd.choice((2,3,3)); h=rnd.choice((7,8,9)); c=rnd.choice(cols)
            s.r(x,y+10-h,w,h,c); s.r(x,y+12-h,w,1,'#00000030'); x+=w
    # robot, console, trophy, box
    s.r(224,28,7,5,'#c9d3e6'); s.r(225,29,2,2,'#39d5ff'); s.r(228,29,2,2,'#39d5ff'); s.r(223,33,9,3,'#8fa0bf'); s.r(227,26,1,2,'#ff5d73')
    s.r(219,57,12,5,'#e8e6f0'); s.r(221,59,3,1,'#444'); s.r(222,58,1,3,'#444'); s.r(226,59,1,1,'#ff5d73'); s.r(228,58,1,1,'#3fc380')
    s.r(205,67,11,7,'#d7a86e'); s.r(210,67,1,7,'#b98a50'); s.r(219,69,10,5,'#ffcf4a'); s.r(219,69,10,1,'#fff0b0')
    # plant on shelf
    s.r(212,19,9,5,'#e07a5f'); s.r(211,18,11,1,'#f0937a')
    for dx,h in ((-5,5),(-3,8),(0,9),(3,8),(5,5)):
        for k in range(h): s.p(216+round(dx*k/h*1.3),17-k,'#4fae6a' if k%2 else '#3c9158')
        s.p(217+round(dx*1.3),18-h,'#6fce86')
    # rug
    s.e(136,86,56,4,P['rug']); s.e(136,86,50,3,P['rug2'])
    # big floor plant left
    s.r(4,68,12,10,'#f0eadc' if not night else '#b8aecb'); s.r(3,67,14,2,'#ffffff' if not night else '#d0c7e2')
    for (cx,cy,rx,ry) in ((5,60,4,3),(14,58,4,3),(9,53,4,4),(3,52,3,3),(16,50,3,3),(10,45,3,3)):
        s.e(cx,cy,rx,ry,'#2f8a57'); s.r(cx-1,cy-1,2,1,'#57b87c')
    for y in range(47,67): s.p(9,y,'#2a6b46')
    # chair behind
    s.r(120,40,32,24,'#3d4b7c' if night else '#5f79c4'); s.r(122,38,28,2,'#4c5d97' if night else '#7a93d8')
    out.append(s.svg())
    # curtains
    c=B()
    c.r(8,10,78,2,P['frame2'])
    for x in range(9,18): c.r(x,12,1,45-(x%3==0),P['curt'] if x%3 else P['curt2'])
    for x in range(77,86): c.r(x,12,1,45-(x%3==0),P['curt'] if x%3 else P['curt2'])
    # sky fx
    if night:
        for i,(x,y) in enumerate(((22,19),(31,24),(40,18),(49,27),(56,33),(27,32),(45,35))):
            b=B().p(x,y,'#fff').p(x-1,y,'#bdb4ff').p(x+1,y,'#bdb4ff').p(x,y-1,'#bdb4ff').p(x,y+1,'#bdb4ff'); out.append(b.svg(f'class="tw" style="animation-delay:-{i*.7:.1f}s"'))
        b=B()
        for k in range(7): b.p(20+k,17+k//2,'#ffffff' if k>4 else '#bdb4ff')
        out.append(b.svg('class="shoot"'))
    else:
        for i,(y,sc) in enumerate(((19,1),(29,0))):
            b=B().r(0,y+2,14,3,'#ffffff').r(3,y,7,3,'#ffffff').r(1,y+4,12,1,'#dff3fb')
            out.append(f'<g clip-path="url(#win)">'+b.svg(f'class="cloud" style="animation-delay:-{i*13}s;animation-duration:{26+i*10}s"')+'</g>')
    f=B().r(wx+ww//2-1,wy,2,wh,P['frame']).r(wx,wy+wh//2,ww,2,P['frame']); out.append(f.svg()); out.append(c.svg())
    # string lights
    s=B(); bulbs=[]
    for x in range(240):
        t=(x%48)/48; y=1+round(5*4*t*(1-t)); s.p(x,y,'#17122e' if night else '#a88763')
        if x%12==6: bulbs.append((x,y+1))
    out.append(s.svg()); bc=['#ff6b81','#ffd166','#5ee0b0','#66b3ff','#c792ff']
    for i,(x,y) in enumerate(bulbs):
        cc=bc[i%5]
        if night: out.append(f'<circle class="bl" style="animation-delay:-{(i%4)*.6:.1f}s" cx="{x+.5}" cy="{y+1}" r="4" fill="{cc}" opacity=".25"/>')
        out.append(B().r(x-1,y,3,2,cc).p(x,y+2,cc).svg(f'class="bl" style="animation-delay:-{(i%4)*.6:.1f}s"'))
    # neon name
    nm='MonkeyDeveloper'; b=B(); W=sum(len(BIG[ch][0])+1 for ch in nm)-1; nx=133-W//2
    if night:
        g=B(); g.t(nx,14,nm,P['neon'],BIG); out.append(g.svg('class="neon" filter="url(#gl)" opacity=".9"'))
    b.t(nx,14,nm,'#ffe3f4' if night else P['neon'],BIG); out.append(b.svg('class="neon"'))
    # monkey
    hx,hy=136,38; br,br2,tan,tan2='#8a5a3a','#6e452b','#f3c99b','#e0ad7c'
    m=B(); m.e(hx,59,14,9,'#4aa88f',lambda i,j:j<63); m.r(hx-5,49,10,2,'#3a8f79'); 
    tail=B()
    hd=B()
    hd.e(hx-13,hy+1,4,4,br).e(hx+13,hy+1,4,4,br).e(hx-13,hy+1,2,2,tan2).e(hx+13,hy+1,2,2,tan2)
    hd.e(hx,hy,12,10,br); hd.s(hx-3,hy-13,["..#.#..",".####..","######."],{'#':br})
    hd.e(hx-4,hy-1,5,5,tan).e(hx+4,hy-1,5,5,tan).e(hx,hy+5,8,4,tan)
    hd.p(hx-1,hy+3,br2).p(hx+1,hy+3,br2); hd.r(hx-4,hy+5,9,1,'#8c3f30').r(hx-3,hy+6,7,1,'#8c3f30').r(hx-2,hy+7,5,1,'#e8707a').p(hx-5,hy+4,'#8c3f30').p(hx+5,hy+4,'#8c3f30')
    hd.r(hx-8,hy+3,2,1,'#f59a86').r(hx+7,hy+3,2,1,'#f59a86')
    # headphones
    for a in range(0,181,3):
        x=hx+round(14*math.cos(math.radians(a))); y=hy-1-round(12*math.sin(math.radians(a))); hd.p(x,y,'#ff5d73'); hd.p(x,y-1,'#ff8495')
    hd.r(hx-17,hy-2,4,8,'#ff5d73').r(hx+14,hy-2,4,8,'#ff5d73').r(hx-17,hy-2,1,8,'#ff8495').r(hx+17,hy-2,1,8,'#c93d55')
    eo=B()
    for ex in (hx-5,hx+3): eo.r(ex,hy-3,3,4,'#2a1a14').p(ex,hy-3,'#ffffff')
    ec=B()
    for ex in (hx-5,hx+3): ec.r(ex,hy-1,3,1,'#2a1a14')
    out.append(m.svg()); out.append('<g class="bob">'+hd.svg()+eo.svg('class="eo"')+ec.svg('class="ec"')+'</g>')
    # desk
    s=B(); s.r(84,63,106,3,P['desk']).r(84,66,106,1,P['desk3']).r(88,67,4,19,P['desk2']).r(182,67,4,19,P['desk2']).r(156,67,26,13,P['desk2']).r(158,69,22,4,P['desk']).r(158,75,22,4,P['desk']).r(167,70,4,1,'#ffe0a8').r(167,76,4,1,'#ffe0a8')
    # monitor left
    s.r(88,41,28,18,'#15142b').r(90,43,24,14,'#1f2040').r(100,59,4,3,'#2a2a45').r(96,62,12,1,'#2a2a45')
    # laptop
    s.r(121,51,31,12,'#cdd3e3').r(122,50,29,1,'#e6eaf5').r(121,61,31,2,'#a4acc4')
    s.s(132,53,[".....b..",".....yy.","....yyy.","b.yyyy..","yyyyo...",".ooo...."],{'y':'#ffd84d','o':'#e0a020','b':'#5b3b1e'})
    # books + lamp + mug
    s.r(172,60,13,3,'#5aa9ff').r(173,57,11,3,'#ff8f5a').r(172,55,12,2,'#5cc9a7')
    s.r(158,61,8,2,'#3a3a55').r(161,49,2,12,'#3a3a55').r(157,46,10,3,'#ffd166').r(159,44,6,2,'#ffd166')
    s.r(152,57,0,0,'#fff')
    mug=B().r(86,57,0,0,'#fff'); s.r(109,0,0,0,'#fff')
    s.r(177,49,6,6,'#ff7ac8').r(183,50,2,1,'#ff7ac8').r(184,51,1,2,'#ff7ac8').r(183,53,2,1,'#ff7ac8').r(177,49,6,1,'#5b3423').r(178,52,2,2,'#ffffff')
    out.append(s.svg())
    if night: out.append('<path d="M157 49h10l14 14h-38z" fill="#ffd166" opacity=".15"/><circle class="gl2" cx="162" cy="50" r="28" fill="url(#lg)"/><ellipse class="gl2" cx="102" cy="50" rx="28" ry="19" fill="url(#bg)"/>')
    # code lines
    cc=['#ff7ac8','#5ee0b0','#ffd166','#66b3ff','#c792ff','#f4f1de']; g=''
    for i in range(14):
        ind=rnd.choice((0,2,2,4)); b=B(); x=91+ind
        for _ in range(rnd.choice((2,3))):
            w=rnd.randrange(2,7); w=min(w,113-x)
            if w>0: b.r(x,44+i*2,w,1,rnd.choice(cc)); x+=w+1
        g+=b.svg()
    out.append(f'<g clip-path="url(#scr)"><g class="scroll">{g}<g transform="translate(0 28)">{g}</g></g></g>')
    # steam
    for i,x in enumerate((178,181)):
        out.append(B().p(x,47,'#fff').p(x+1,46,'#fff').p(x+1,45,'#fff').p(x,44,'#fff').p(x,43,'#fff').svg(f'class="st" style="animation-delay:-{i*1.1}s"'))
    # hands
    for i,x in enumerate((119,149)):
        out.append(B().r(x,59,6,4,br).r(x+1,61,4,2,tan2).svg(f'class="h{i}"'))
    # music notes
    for i,(x,y) in enumerate(((113,33),(106,28))):
        out.append(B().r(x+2,y,1,5,P['txt']).r(x+3,y,2,1,P['txt']).r(x,y+4,3,2,P['txt']).svg(f'class="nt" style="animation-delay:-{i*2}s"'))
    # puppy on cushion
    s=B(); s.e(53,83,20,3,'#e85d75').e(53,82,18,2,'#f27d91'); out.append(s.svg())
    g1,g2,g3,g4=('#ecc88f','#f8e4bd','#cf9c5c','#b9854a') if night else ('#eec27f','#fbe6bb','#d29a52','#b47b3c')
    out.append(B().r(66,77,3,3,g1).r(68,75,3,3,g1).r(70,73,3,3,g2).r(69,78,2,1,g3).p(72,72,g2).svg('class="wag"'))
    c=B(); c.e(57,77,11,5,g1).e(56,74,8,1,g2).e(62,79,5,3,g1).r(58,82,9,1,g3).r(60,80,7,2,g2).r(66,80,1,2,g3)
    for x,y in ((52,76),(56,77),(60,75),(55,80)): c.r(x,y,2,1,g3)
    c.r(40,81,11,2,g2).r(40,82,1,1,g3).r(42,82,1,1,g3)
    c.e(44,75,6,5,g1).e(43,71,4,1,g2).e(38,78,4,2,g2).r(34,76,2,2,'#2a1a14').r(36,80,4,1,g3)
    c.p(40,74,'#4a2f1d').r(41,75,2,1,'#4a2f1d').p(43,74,'#4a2f1d').e(49,76,2,4,g3).r(48,79,3,2,g4).r(48,72,2,1,g3)
    out.append(c.svg('class="cat"'))
    out.append(B().r(25,82,9,2,'#b98cd9').r(25,82,9,1,'#d3aef0').p(27,83,'#9a6cbd').p(30,83,'#9a6cbd').svg())
    for i,(x,y) in enumerate(((34,68),(30,62))):
        b=B(); b.t(x,y,'Z',P['txt'],SM); out.append(b.svg(f'class="zz" style="animation-delay:-{i*1.5}s"'))
    css='''g,circle,rect{transform-box:view-box}
.tw{animation:tw 3.5s steps(3) infinite}@keyframes tw{50%{opacity:.1}}
.bl{animation:bl 2.4s steps(2) infinite}@keyframes bl{50%{opacity:.35}}
.shoot{opacity:0;animation:sh 9s linear infinite}@keyframes sh{0%,86%{opacity:0;transform:translate(0,0)}88%{opacity:1}96%{opacity:0;transform:translate(34px,17px)}100%{opacity:0;transform:translate(34px,17px)}}
.cloud{animation:cl 26s linear infinite}@keyframes cl{from{transform:translate(0px,0)}to{transform:translate(82px,0)}}
.neon{animation:ne 7s infinite}@keyframes ne{0%,91%,94%,97%,100%{opacity:1}92.5%,95.5%{opacity:.35}}
.bob{animation:bo 1.2s steps(1) infinite}@keyframes bo{50%{transform:translate(0,1px)}}
.eo{animation:eo 4.6s steps(1) infinite}@keyframes eo{0%,100%{opacity:1}94%{opacity:0}98%{opacity:1}}
.ec{opacity:0;animation:ec 4.6s steps(1) infinite}@keyframes ec{0%,100%{opacity:0}94%{opacity:1}98%{opacity:0}}
.h0,.h1{animation:ha .36s steps(1) infinite}.h1{animation-delay:-.18s}@keyframes ha{50%{transform:translate(0,-1px)}}
.scroll{animation:sc 14s steps(14) infinite}@keyframes sc{to{transform:translate(0,-28px)}}
.st{animation:st 2.2s linear infinite}@keyframes st{0%{opacity:0;transform:translate(0,2px)}40%{opacity:.7}100%{opacity:0;transform:translate(1px,-4px)}}
.nt{animation:nt 4s linear infinite}@keyframes nt{0%{opacity:0;transform:translate(0,3px)}30%{opacity:1}100%{opacity:0;transform:translate(2px,-7px)}}
.cat{animation:ca 3s steps(1) infinite}@keyframes ca{50%{transform:translate(0,1px)}}
.wag{animation:wa 3.6s steps(1) infinite}@keyframes wa{0%,8%,16%,24%,100%{transform:translate(0,0)}4%,12%,20%{transform:translate(0,-2px)}}
.zz{animation:nt 3s linear infinite}
.gl2{animation:g2 5s ease-in-out infinite}@keyframes g2{50%{opacity:.6}}'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 92" width="1200" height="460" shape-rendering="crispEdges" role="img" aria-label="MonkeyDeveloper"><defs><clipPath id="all"><rect width="240" height="92" rx="3"/></clipPath><clipPath id="win"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}"/></clipPath><clipPath id="scr"><rect x="90" y="43" width="24" height="14"/></clipPath><radialGradient id="lg"><stop offset="0" stop-color="#ffd166" stop-opacity=".38"/><stop offset="1" stop-color="#ffd166" stop-opacity="0"/></radialGradient><radialGradient id="bg"><stop offset="0" stop-color="#66b3ff" stop-opacity=".3"/><stop offset="1" stop-color="#66b3ff" stop-opacity="0"/></radialGradient><filter id="gl" x="-20%" y="-100%" width="140%" height="300%"><feGaussianBlur stdDeviation="1.6"/></filter></defs><style>{css}</style><g clip-path="url(#all)">{''.join(out)}</g></svg>'''
if __name__=='__main__':
    for n,f in ((1,'room-night.svg'),(0,'room-day.svg')): open(f,'w',encoding='utf-8',newline='\n').write(room(n))
