#!/snap/bin/pypy3
import sys
from copy import deepcopy
import math
from functools import cache
from collections import Counter, deque, defaultdict

D = sys.stdin.read().strip()

ans = 1
for G in D.split('\n\n'):
    G = [list(row) for row in G.splitlines()]
    R = len(G)
    C = len(G[0])
    robots = []
    ends = []
    for r in range(R):
        for c in range(C):
            if G[r][c]=='@':
                robots.append((r,c))
            elif G[r][c]=='S':
                ends.add((r,c))
    assert len(robots) == len(ends)
    print(robots, ends)

    g_ans = 0
    for sr,sc in robots:
        Q = deque([])
        Q.append((0,sr,sc))
        SEEN = set()
        while Q:
            d,r,c = Q.popleft()
            if not (0<=r<R and 0<=c<C):
                continue
            if G[r][c]=='#':
                continue
            if (r,c) in ends:
                g_ans += d
                break
            if (r,c) in SEEN:
                continue
            SEEN.add((r,c))
            for dr,dc in [(-1,0),(1,0),(0,1),(0,-1)]:
                Q.append((d+1, r+dr,c+dc))
    ans *= g_ans
print(ans)

