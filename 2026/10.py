#!/snap/bin/pypy3
import sys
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
    # [(1, 1), (1, 7), (1, 19), (1, 37), (1, 55)] 25
    # apparently 25
    # 33 ? 34 72 533
    idx += 1
    print(idx)
    #if idx != 1:
    #    continue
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
    def doBFS(start):
        Q = deque([])
        Q.append((0, start))
        SEEN = set()
        while Q:
            d,P = Q.popleft()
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
            #if len(SEEN) % 100000 == 0:
            # print(len(SEEN))

            for dr,dc in [(-1,0),(1,0),(0,1),(0,-1)]:
                NP = []
                for r,c in P:
                    rr,cc = r+dr,c+dc
                    assert 0<=rr<R and 0<=cc<C
                    if G[rr][cc]=='#':
                        NP.append((r,c))
                    else:
                        NP.append((rr,cc))
                Q.append((d+1, NP))

    g_ans = 0
    for k in range(5):
        for A in itertools.combinations(robots, k):
            score = doBFS(tuple(A))
            if score > g_ans:
                print(A, score)
                g_ans = score
    ans *= g_ans
print(ans)

