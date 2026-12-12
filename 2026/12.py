#!/snap/bin/pypy3
import sys
import random
import heapq
import time
from copy import deepcopy
from functools import cache
import itertools
import math
from functools import cache
from collections import Counter, deque, defaultdict

D = sys.stdin.read().strip()

# 8 recursive expansions

def BFS(G, r, c):
    Q = deque([])
    Q.append((0,r,c))
    ANS = {}
    while Q:
        d,r,c = Q.popleft()
        if not (0<=r<len(G) and 0<=c<len(G[r])):
            continue
        if G[r][c]=='#':
            continue
        if (r,c) in ANS:
            continue
        ANS[(r,c)] = d
        for dr,dc in [(-1,0),(1,0),(0,1),(0,-1)]:
            Q.append((d+1,r+dr,c+dc))
    return ANS


# start anywhere on the left. end anywhere on the right
# each room has one entrance on each side (left, right, top, bottom)
RECUR = {}
MUNDANE = {}
DIST = {}
rooms = D.split('\n\n\n')
R = None
C = None
for room in rooms:
    name, G1, G2 = room.split('\n\n')
    G1 = [list(row) for row in G1.splitlines()]
    G2 = [list(row) for row in G2.splitlines()]
    name = name.removeprefix('Room "').removesuffix('":')
    RECUR[name] = G1
    MUNDANE[name] = G2
    if R is None:
        R = len(G1)
        C = len(G1[0])
    assert len(G1) == len(G2) == R
    assert len(G1[0]) == len(G2[0]) == C
    V = []
    for r in range(R):
        if G2[r][0]=='.':
            V.append(('LEFT',r,0))
        if G2[r][C-1]=='.':
            V.append(('RIGHT',r,C-1))
    for c in range(C):
        if G2[0][c]=='.':
            V.append(('UP',0,c))
        if G2[R-1][c]=='.':
            V.append(('DOWN',R-1,c))
    assert len(V)==4
    DIST[name] = {}
    print(V)
    for n1,r1,c1 in V:
        for n2,r2,c2 in V:
            if n1<n2:
                distance = BFS(G2, r1, c1).get((r2,c2), None)
                if distance is not None:
                    DIST[name][(n1,n2)] = distance
                    DIST[name][(n2,n1)] = distance
                    print(f'{name=} {(n1,r1,c1)=} {(n2,r2,c2)=} {distance=}')

# start: left|right|up|down
# end:   left|right|up|down

@cache
def solve(name, depth, start, end):
    if depth == 0:
        ans = DIST[name].get((start, end), None)
        #print(f'MUNDANE {name=} {start=} {end=} {ans=}')
        return ans
    else:
        Q = []
        SEEN = set()
        END = set()
        for i in range(R):
            start_r, start_c = {'LEFT': (i, 0), 'RIGHT': (i,C-1), 'UP': (0,i), 'DOWN': (R-1,i)}[start]
            heapq.heappush(Q, (0, start_r, start_c, start))
            end_r, end_c = {'LEFT': (i, 0), 'RIGHT': (i,C-1), 'UP': (0,i), 'DOWN': (R-1,i)}[end]
            END.add((end_r, end_c, end))
        while Q:
            d,r,c,side = heapq.heappop(Q)
            if not (0<=r<R and 0<=c<C):
                continue
            if (r,c,side) in SEEN:
                continue
            SEEN.add((r,c,side))
            #print(f'{name=} {depth=} {start=} {end=} {(r,c,side)=} {d=}')
            if (r,c,side) in END:
                return d
            # move within current square
            for new_side in ['LEFT', 'RIGHT', 'UP', 'DOWN']:
                if new_side != side:
                    cost = solve(RECUR[name][r][c], depth-1, side, new_side)
                    if cost is not None:
                        heapq.heappush(Q, (d+cost, r, c, new_side))
            # move between squares
            new_side,dr,dc = {'LEFT': ('RIGHT',0,-1), 'RIGHT': ('LEFT',0,1), 'UP': ('DOWN',-1,0), 'DOWN': ('UP',1,0)}[side]
            heapq.heappush(Q, (d+1, r+dr, c+dc, new_side))

ans = solve('T', 9, 'LEFT', 'RIGHT')
print(ans)
