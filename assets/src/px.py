class B:
    def __init__(s): s.d={}
    def p(s,x,y,c):
        if c is None: s.d.pop((x,y),None)
        elif len(c)==9:
            o=s.d.get((x,y)); a=int(c[7:],16)/255
            if o: s.d[(x,y)]='#'+''.join('%02x'%round(int(o[k:k+2],16)*(1-a)+int(c[k:k+2],16)*a) for k in (1,3,5))
        else: s.d[(x,y)]=c if len(c)==7 else '#'+''.join(k*2 for k in c[1:])
        return s
    def r(s,x,y,w,h,c):
        for j in range(y,y+h):
            for i in range(x,x+w): s.p(i,j,c)
        return s
    def e(s,cx,cy,rx,ry,c,clip=None):
        import math
        for j in range(math.floor(cy-ry),math.ceil(cy+ry)+1):
            for i in range(math.floor(cx-rx),math.ceil(cx+rx)+1):
                if ((i-cx)/(rx+.3))**2+((j-cy)/(ry+.3))**2<=1 and (clip is None or clip(i,j)): s.p(i,j,c)
        return s
    def s(s,x,y,rows,pal):
        for j,row in enumerate(rows):
            for i,ch in enumerate(row):
                if ch in pal: s.p(x+i,y+j,pal[ch])
        return s
    def t(s,x,y,txt,c,font):
        for ch in txt:
            g=font[ch]
            for j,row in enumerate(g):
                for i,v in enumerate(row):
                    if v=='#': s.p(x+i,y+j,c)
            x+=len(g[0])+1
        return s
    def svg(s,attr=''):
        by={}
        for (x,y),c in s.d.items(): by.setdefault(c,{}).setdefault(y,[]).append(x)
        out=[]
        for c,rows in by.items():
            runs={}
            for y,xs in rows.items():
                xs.sort(); a=xs[0];q=a
                for v in xs[1:]+[None]:
                    if v is None or v!=q+1:
                        runs.setdefault((a,q-a+1),[]).append(y); a=v
                    q=v
            d=''
            for (a,w),ys in runs.items():
                ys.sort(); m=ys[0];q=m
                for v in ys[1:]+[None]:
                    if v is None or v!=q+1:
                        d+=f'M{a} {m}h{w}v{q-m+1}h-{w}z'; m=v
                    q=v
            out.append(f'<path fill="{c}" d="{d}"/>')
        return f'<g {attr}>'+''.join(out)+'</g>' if attr else ''.join(out)
def F(txt,h):
    f={}
    for blk in txt.strip().split('\n\n'):
        l=blk.split('\n'); f[l[0]]=[r.replace('.',' ') for r in l[1:1+h]]
    return f
BIG=F("""m
.....
.....
####.
#.#.#
#.#.#
#.#.#
#.#.#

o
.....
.....
.###.
#...#
#...#
#...#
.###.

n
.....
.....
####.
#...#
#...#
#...#
#...#

k
#....
#....
#..#.
#.#..
##...
#.#..
#..#.

e
.....
.....
.###.
#...#
#####
#....
.###.

y
.....
.....
#...#
#...#
.####
....#
.###.

a
.....
.....
.###.
....#
.####
#...#
.####

g
.....
.....
.####
#...#
.####
....#
.###.

i
.#.
...
##.
.#.
.#.
.#.
###

c
.....
.....
.####
#....
#....
#....
.####

9
.###.
#...#
#...#
.####
....#
....#
.###.

2
.###.
#...#
....#
...#.
..#..
.#...
#####""",7)
SM={'A': [' # ', '# #', '###', '# #', '# #'], 'C': [' ##', '#  ', '#  ', '#  ', ' ##'], 'E': ['###', '#  ', '## ', '#  ', '###'], 'G': [' ##', '#  ', '# #', '# #', ' ##'], 'H': ['# #', '# #', '###', '# #', '# #'], 'I': ['#', '#', '#', '#', '#'], 'J': ['  #', '  #', '  #', '# #', ' # '], 'L': ['#  ', '#  ', '#  ', '#  ', '###'], 'N': ['#  #', '## #', '# ##', '#  #', '#  #'], 'O': ['###', '# #', '# #', '# #', '###'], 'P': ['## ', '# #', '## ', '#  ', '#  '], 'R': ['## ', '# #', '## ', '# #', '# #'], 'S': [' ##', '#  ', ' # ', '  #', '## '], 'T': ['###', ' # ', ' # ', ' # ', ' # '], 'U': ['# #', '# #', '# #', '# #', '###'], 'V': ['# #', '# #', '# #', '# #', ' # '], 'Y': ['# #', '# #', ' # ', ' # ', ' # '], 'Z': ['###', '  #', ' # ', '#  ', '###']}
BIG.update({'M': ['#   #', '## ##', '# # #', '# # #', '#   #', '#   #', '#   #'], 'D': ['#### ', '#   #', '#   #', '#   #', '#   #', '#   #', '#### '], 'v': ['     ', '     ', '#   #', '#   #', '#   #', ' # # ', '  #  '], 'l': ['## ', ' # ', ' # ', ' # ', ' # ', ' # ', '###'], 'r': ['     ', '     ', '# ## ', '##  #', '#    ', '#    ', '#    '], 'p': ['     ', '     ', '#### ', '#   #', '#### ', '#    ', '#    '], 'k': ['#   ', '#   ', '#  #', '# # ', '##  ', '# # ', '#  #']})
