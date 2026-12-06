#!/snap/bin/pypy3
import sys
import math
from collections import Counter, deque
D = sys.stdin.read().strip()
E = {}
for line in D.splitlines():
    st,es = line.split('-')
    es = es.split(',')
    E[st] = set(es)
for x,ys in sorted(E.items()):
    for y in ys:
        if y not in E:
            E[y] = set()
        E[y].add(x)

def D(s):
    Q = deque([])
    Q.append((0,s))
    D = {}
    while Q:
        d,x = Q.popleft()
        if x in D:
            continue
        D[x] = d
        for y in E[x]:
            Q.append((d+1,y))
    return D

C = {}
C['1'] = (47,30)
C['2'] = (29,59)
C['3'] = (56,35)
assert '1' in E
assert '2' in E
assert '3' in E
assert '2026' in E

Ds = []
for x,ys in E.items():
    if len(ys)==2:
        Ds.append(D(x))
for x in E:
    if all(D[x]==Ds[0][x] for D in Ds):
        print(x)

OPTS = {idx: [] for idx in range(4)}
for idx in range(4):
    for x in range(100):
        for y in range(100):
            ok = True
            for name,(xx,yy) in C.items():
                dname = abs(x-xx)+abs(y-yy)
                if dname != Ds[idx][name]:
                    ok = False
            if ok:
                OPTS[idx].append((x,y))
                #print(idx,x,y)

for x in range(100):
    for y in range(100):
        ok = True
        for idx in range(4):
            d_idx = abs(x-OPTS[idx][0][0])+abs(y-OPTS[idx][0][1])
            if d_idx != Ds[idx]['2026']:
                ok = False
        if ok:
            print(f'{x},{y}')
