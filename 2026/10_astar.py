#!/snap/bin/pypy3
import sys
import heapq
import random
import time
from copy import deepcopy
from functools import cache
import itertools
import math
from functools import cache
from collections import Counter, deque, defaultdict

D = sys.stdin.read().strip()

idx = 0
ans = 1
for G in D.split('\n\n'):
    # apparently 25
    # 33 ? 34 72 533
    idx += 1
    print(idx)
    if idx != 1:
        continue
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
                ends.append((r,c))
    assert len(robots) == len(ends)
    for i in range(len(robots)):
        assert ends[i][0]-robots[i][0]==ends[0][0]-robots[0][0]
        assert ends[i][1]-robots[i][1]==ends[0][1]-robots[0][1]
    ends = set(ends)

    @cache
    def heuristic(P):
        A = P[:3]
        return doBFS(A, H=lambda P: 0)

    def doBFS(start, H):
        Q = []
        heapq.heappush(Q, (0+H(tuple(start)), 0, start))
        SEEN = set()
        while Q:
            score,d,P = heapq.heappop(Q)
            if all(p in ends for p in P):
                return d
            ok = True
            for r,c in P:
                if not (0<=r<R and 0<=c<C):
                    ok = False
                if G[r][c]=='#':
                    ok = False
            if not ok:
                continue
            if tuple(P) in SEEN:
                continue
            SEEN.add(tuple(P))
            if len(SEEN) % 100000 == 0:
                print(len(SEEN))

            for dr,dc in [(-1,0),(1,0),(0,1),(0,-1)]:
                NP = []
                for r,c in P:
                    rr,cc = r+dr,c+dc
                    assert 0<=rr<R and 0<=cc<C
                    if G[rr][cc]=='#':
                        NP.append((r,c))
                    else:
                        NP.append((rr,cc))
                heapq.heappush(Q, (d+1+H(tuple(NP)), d+1, NP))

    S1 = doBFS(robots, H=heuristic)
    print(S1)
    #print(g_ans)
    #ans *= g_ans
print(ans)

