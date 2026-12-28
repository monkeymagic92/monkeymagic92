import math,random
from px import *
def wrap(w,h,css,body,label,defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w*5}" height="{h*5}" shape-rendering="crispEdges" role="img" aria-label="{label}"><defs><clipPath id="all"><rect width="{w}" height="{h}" rx="3"/></clipPath>{defs}</defs><style>{css}</style><g clip-path="url(#all)">{body}</g></svg>'
def ring(b,cx,cy,rx,ry,rot,c):
    for a in range(0,360,4):
        x=rx*math.cos(math.radians(a)); y=ry*math.sin(math.radians(a)); r=math.radians(rot)
        b.p(round(cx+x*math.cos(r)-y*math.sin(r)),round(cy+x*math.sin(r)+y*math.cos(r)),c)
def shelf(night):
    w1,w2,desk,d2,d3,tx=('#2b2350','#322959','#a86b3f','#8a5432','#6d4027','#ffe3b8') if night else ('#f6dfc0','#f9e6cc','#c98550','#ad6d3e','#8f5730','#fff3df')
    s=B().r(0,0,240,34,w1)
    for x in range(0,240,16): s.r(x,0,8,34,w2)
    s.r(4,22,232,2,desk).r(4,24,232,8,d2).r(4,32,232,1,d3)
    out=[s.svg()]
    def java(b,x,y): b.r(x+3,y+7,8,6,'#4b8bd4').r(x+4,y+13,6,1,'#356aa8').r(x+11,y+8,2,1,'#4b8bd4').r(x+12,y+9,1,2,'#4b8bd4').r(x+11,y+11,2,1,'#4b8bd4').r(x+3,y+7,8,1,'#7fb4ee').r(x+2,y+15,10,1,'#4b8bd4').s(x+4,y+0,["..#...",".#..#.",".#.#..","..#.#.","..#.#.",".#.#.."],{'#':'#ff6b4a'})
    def spring(b,x,y): b.e(x+7,y+8,7,7,'#6db33f').s(x+3,y+4,[".......#","..#####.",".######.",".#####..","######..",".####...","#.......","........"],{'#':'#ffffff'}).p(x+3,y+11,'#ffffff')
    def vue(b,x,y):
        for j in range(13):
            for i in range(15):
                k=abs(i-7)
                if k<=7-j*.55 and k>=0:
                    c='#41b883' if k>=4-j*.55+.4 else None
                    if c is None and k>=1.6-j*.55: c='#4a6480' if night else '#35495e'
                    if c is None: continue
                    b.p(x+i,y+2+j,c)
    def react(b,x,y):
        for r in (0,60,120): ring(b,x+7,y+8,7.4,2.9,r,'#4fd3f7')
        b.r(x+6,y+7,3,3,'#4fd3f7')
    def ts(b,x,y): b.r(x+1,y+2,14,14,'#3178c6').t(x+6,y+9,'TS','#ffffff',SM)
    def js(b,x,y): b.r(x+1,y+2,14,14,'#f7df1e').t(x+6,y+9,'JS','#2b2b2b',SM)
    def py(b,x,y):
        b.r(x+4,y+1,7,4,'#4a8cc7').r(x+1,y+5,10,4,'#4a8cc7').r(x+1,y+9,3,3,'#4a8cc7').p(x+5,y+2,'#ffffff')
        b.r(x+5,y+12,7,4,'#ffd43b').r(x+5,y+9,10,3,'#ffd43b').r(x+12,y+5,3,5,'#ffd43b').p(x+10,y+14,'#ffffff')
    def ora(b,x,y):
        b.r(x+2,y+3,12,12,'#e2483d').e(x+7.5,y+15,5.7,1,'#e2483d').r(x+3,y+2,10,1,'#ff8a7a').r(x+2,y+3,12,1,'#ff8a7a').r(x+3,y+4,10,1,'#ff8a7a')
        for k in (8,12): b.r(x+2,y+k,12,1,'#a82e26')
        b.p(x+11,y+6,'#fff').p(x+11,y+10,'#fff').p(x+11,y+14,'#fff')
    it=[('JAVA',java),('SPRING',spring),('ORACLE',ora),('VUE',vue),('REACT',react),('JS',js),('TS',ts),('PYTHON',py)]
    for i,(n,f) in enumerate(it):
        cx=(18,47,79,107,135,162,188,218)[i]; b=B(); f(b,round(cx-7.5),6); out.append(b.svg(f'class="hop" style="animation-delay:{i*.18:.2f}s"'))
        W=sum(len(SM[c][0])+1 for c in n)-1; out.append(B().t(round(cx-W/2),26,n,tx,SM).svg())
    return wrap(240,34,'.hop{animation:hop 4s steps(1) infinite}@keyframes hop{0%,20%,100%{transform:translate(0,0)}4%,14%{transform:translate(0,-2px)}8%{transform:translate(0,-4px)}}',''.join(out),'Java, Spring, Oracle, Vue, React, JavaScript, TypeScript, Python')
def run(night):
    rnd=random.Random(3); H=36
    sky=['#141237','#1d1a4b','#2a2463','#3d2f7a'] if night else ['#7fcdf4','#95d8f7','#aee3fa','#cbeffc']
    hill,hill2,gr,gr2,dirt=('#2c2a63','#23214f','#2f6b4f','#3f8a63','#3a2a3f') if night else ('#a6d9a0','#8ccb8c','#5dbb63','#7fd07f','#b98558')
    out=[]; s=B()
    for j in range(H): s.r(0,j,240,1,sky[min(3,j*4//28)])
    if night:
        s.e(212,8,4,4,'#fff3c4').e(214,6,3,3,sky[0])
        for _ in range(34): s.p(rnd.randrange(240),rnd.randrange(16),'#bdb4ff')
    else: s.e(212,8,4,4,'#ffd84d')
    out.append(s.svg())
    def tile(b,cls): t=b.svg(); return f'<g class="{cls}">{t}<g transform="translate(240 0)">{t}</g></g>'
    b=B()
    for x in range(240):
        a=2*math.pi*x/240; h=round(8+3*math.sin(2*a)+2*math.sin(5*a+1)); b.r(x,30-h,1,h,hill)
        h=round(4+2*math.sin(3*a+2)+1.5*math.sin(7*a)); b.r(x,30-h,1,h,hill2)
    out.append(tile(b,'far'))
    b=B(); leaf,leaf2=('#2f7d59','#46a477') if night else ('#3f9f58','#66c274')
    for x in (14,74,150,205):
        b.r(x-1,20,2,9,'#7a5235'); b.e(x,14,6,5,leaf).e(x-4,17,4,3,leaf).e(x+4,17,4,3,leaf).r(x-3,11,3,1,leaf2).r(x+1,13,2,1,leaf2).r(x-5,16,2,1,leaf2)
    for x in (44,110,182): b.e(x,27,5,2,leaf).r(x-2,26,2,1,leaf2).p(x+2,27,'#ff7a90').p(x-3,27,'#ffd166')
    for x in (96,228):
        b.r(x,13,1,16,'#50506e' if night else '#8a8aa0').r(x-1,11,3,3,'#ffd166' if night else '#f4f1de')
    b.r(0,29,240,2,gr2).r(0,31,240,2,gr).r(0,33,240,3,dirt)
    for _ in range(46): b.p(rnd.randrange(240),rnd.choice((28,28,30)),gr if rnd.random()<.5 else gr2)
    for _ in range(30): b.r(rnd.randrange(238),rnd.choice((34,35)),2,1,'#00000040')
    out.append(tile(b,'near'))
    br,br2,tan='#8a5a3a','#6e452b','#f3c99b'
    def monkey(k):
        m=B(); x,y=86,12
        m.s(x-7,y+1,["..###...",".#...#..",".#......",".##.....","..##....","...###.."],{'#':br2})
        legs=[[(3,14,-1),(9,14,1)],[(6,14,0),(7,14,0)]][k]
        if k==0:
            m.r(x-1,y+13,4,2,br2).r(x-3,y+14,3,2,tan).r(x+8,y+13,4,2,br).r(x+11,y+14,3,2,tan)
        else:
            m.r(x+3,y+13,3,3,br2).r(x+3,y+15,4,1,tan).r(x+6,y+13,3,3,br).r(x+6,y+15,4,1,tan)
        m.e(x+5,y+9,5,4,'#4aa88f')
        if k==0: m.r(x+9,y+8,5,2,br).r(x+14,y+7,2,2,tan).r(x-1,y+9,3,2,br2)
        else: m.r(x+7,y+10,4,2,br).r(x+11,y+10,2,2,tan)
        m.e(x+11,y+2,6,5,br).e(x+6,y+2,2,2,br2).p(x+6,y+2,tan).e(x+14,y+1,2,2,tan).e(x+14,y+4,3,2,tan)
        m.r(x+14,y+0,1,2,'#2a1a14').r(x+14,y+5,3,1,'#8c3f30').r(x+4,y-1,3,1,'#ff5d73').r(x+5,y-3,2,2,'#ff5d73').r(x+6,y-4,8,1,'#ff5d73').e(x+6,y+2,1,2,'#ff5d73')
        return m
    out.append('<g class="jump">'+monkey(0).svg('class="f0"')+monkey(1).svg('class="f1"')+'</g>')
    bn=B().s(134,13,["......b.","......yy","......yy",".....yyy","b...yyyo","yyyyyyo.",".yyyoo.."],{'y':'#ffe14a','o':'#e0a020','b':'#5b3b1e'})
    wa=B().s(130,11,["##..","###.",".###","..##"],{'#':'#ffffff'}); wb=B().s(130,16,["..##",".###","###."],{'#':'#ffffff'})
    out.append('<g class="fly">'+wa.svg('class="f0"')+wb.svg('class="f1"')+bn.svg()+'</g>')
    for i,x in enumerate((80,76,72)): out.append(B().r(x,27,2,1,'#ffffff').svg(f'class="du" style="animation-delay:-{i*.2}s"'))
    css='''.far{animation:mv 40s linear infinite}.near{animation:mv 9s steps(240) infinite}@keyframes mv{to{transform:translate(-240px,0)}}
.f0{animation:f 0.36s steps(1) infinite}@keyframes f{0%{opacity:1}50%{opacity:0}}.f1{opacity:0;animation:g .36s steps(1) infinite}@keyframes g{0%{opacity:0}50%{opacity:1}}
.jump{animation:j 4.5s steps(12) infinite}@keyframes j{0%,70%,100%{transform:translate(0,0)}85%{transform:translate(6px,-7px)}}
.fly{animation:fl 1.5s steps(5) infinite}@keyframes fl{50%{transform:translate(1px,-3px)}}
.du{animation:d .6s steps(4) infinite}@keyframes d{0%{opacity:.8}100%{opacity:0;transform:translate(-5px,-2px)}}'''
    return wrap(240,H,css,''.join(out),'monkey chasing a flying banana')
for n,k in ((1,'night'),(0,'day')):
    open(f'shelf-{k}.svg','w',encoding='utf-8',newline='\n').write(shelf(n)); open(f'run-{k}.svg','w',encoding='utf-8',newline='\n').write(run(n))
