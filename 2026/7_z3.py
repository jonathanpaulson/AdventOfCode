#!/snap/bin/pypy3
import sys
import math
from collections import Counter, deque, defaultdict
from z3 import *
D = sys.stdin.read().strip()

# X is between Y and Z
# W is between Y and Z
# X==W

S = Solver()

def xv(name):
    return Real(f'X_{name}')
def yv(name):
    return Real(f'Y_{name}')


C = {}
Q = []
FROM = []
BETWEEN = []
V = set()
for line in D.splitlines():
    S.push()
    if 'is at' in line:
        name = line.split()[0]
        pos = line.split()[-1]
        x,y = pos.split(',')
        x,y = int(x),int(y)
        S.add(xv(name) == x)
        S.add(yv(name) == y)
        C[name] = (x,y)
        V.add(name)
    elif 'from' in line:
        W = line.split()
        name1 = W[0]
        name2 = W[-1]
        V.add(name1)
        V.add(name2)
        dpos = W[2]
        dx,dy = dpos.split(',')
        dx,dy = int(dx),int(dy)
        Q.append((name1,name2, dx,dy))
        Q.append((name2,name1,-dx,-dy))
        FROM.append((name1,name2,dx,dy))
        S.add(xv(name1) == xv(name2) + dx)
        S.add(yv(name1) == yv(name2) + dy)
    elif 'between' in line:
        W = line.split()
        name1 = W[0]
        name2 = W[3]
        name3 = W[-1]
        V.add(name1)
        V.add(name2)
        V.add(name3)
        assert len({name1,name2,name3}) == 3
        # name1 == (name2+name3)/2
        Q.append((name1,name2,name3))
        Q.append((name2,name1,name3,'A','A'))
        Q.append((name3,name1,name2,'A','A'))
        BETWEEN.append((name1,name2,name3))
        S.add(xv(name1)*2 == xv(name2)+xv(name3))
        S.add(yv(name1)*2 == yv(name2)+yv(name3))
    else:
        assert False
    if S.check() == unsat:
        S.pop()
        print(f'BAD {line}')
    else:
        pass
    #print(line,S.check())
print(S.check())
M = S.model()
print(f"{M[xv('SHOVEL')]},{M[yv('SHOVEL')]}")
print(f"{M[xv('X')]},{M[yv('X')]}")
assert False

UF = {x: x for x in V}
def find(x):
    if x not in UF:
        return x
    if UF[x]==x:
        return x
    UF[x] = find(UF[x])
    return find(UF[x])
def mix(x,y):
    UF[find(x)] = find(y)

while True:
    done = True
    DEF = defaultdict(set)
    DEF2 = defaultdict(set)
    DEF3 = defaultdict(set)
    for x,y,z in BETWEEN:
        x = find(x)
        y = find(y)
        z = find(z)
        DEF[(y,z)].add(x)
        DEF[(z,y)].add(x)
        DEF2[(x,z)].add(y)
        DEF2[(z,x)].add(y)
        DEF2[(x,y)].add(z)
        DEF2[(y,x)].add(z)
    for n1,n2,dx,dy in FROM:
        n1 = find(n1)
        n2 = find(n2)
        DEF3[(n1,dx,dy)].add(n2)
        DEF3[(n2,-dx,-dy)].add(n1)

    for D in [DEF,DEF2,DEF3]:
        for k,v in D.items():
            if len(v)>1:
                done = False
                for x in v:
                    for y in v:
                        if x!=y:
                            mix(x,y)
    print(done)
    if done:
        break
NQ = []
for E in Q:
    NE = [find(x) for x in E]
    NQ.append(NE)
Q = NQ

#print(len(XS))
#print(set(XS) & set(C.keys()))

while len(Q) > 0:
    done = True
    for E in Q:
        if E[0] in C:
            pass
        elif len(E)==2 and E[1] in C:
            print(f'EQ {E=}')
            C[E[0]] = C[E[1]]
            done = False
        elif len(E)==4 and E[1] in C:
            #print(f'FROM {E=}')
            x0,y0 = C[E[1]]
            C[E[0]] = (x0+E[2],y0+E[3])
            done = False
        elif len(E)==3 and E[1] in C and E[2] in C:
            #print(f'BETWEEN {E=}')
            x0,y0 = C[E[1]]
            x1,y1 = C[E[2]]
            #assert (x0+x1)%2==0
            C[E[0]] = ((x0+x1)/2, (y0+y1)/2)
            done = False
        elif len(E)==5 and E[1] in C and E[2] in C:
            #print(f'B2 {E=}')
            name1 = E[1]
            name2 = E[2]
            # C[name1]*2 - C[name2] == C[k]
            x0,y0 = C[name1]
            x1,y1 = C[name2]
            C[E[0]] = (x0*2-x1, y0*2-y1)
            done = False
    NQ = []
    for e in Q:
        if e[0] not in C:
            NQ.append(e)
    Q = NQ
    if done:
        break
    if 'X' in C:
        break

print('='*80)
G = defaultdict(set)
for E in Q:
    if len(E)==4:
        G[E[0]].add(E[1])
        G[E[1]].add(E[0])
    elif len(E)==3 or len(E)==5:
        G[E[0]].add(E[1])
        G[E[0]].add(E[2])
        G[E[1]].add(E[0])
        G[E[1]].add(E[2])
        G[E[2]].add(E[0])
        G[E[2]].add(E[1])
XS = set()
Q2 = deque([])
Q2.append(find('X'))
while Q2:
    x = Q2.popleft()
    if x in XS:
        continue
    XS.add(x)
    for y in G[x]:
        Q2.append(y)
print(len(Q))
print(len(C))
print(len(XS))
print(set(XS) & set(C.keys()))
for x in sorted(G):
    print(x, [(y,y in C) for y in G[x]])
for E in Q:
    if any([x in C for x in E]):
        print(E, [x in C for x in E])
    #print(E, [x in C for x in E])
print(C[find('X')])
