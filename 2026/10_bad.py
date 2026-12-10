#!/snap/bin/pypy3
import sys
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

    def solveRobots(A):

    @cache
    def getPredecessors(P):
        # we want to know what positions could've gotten here after a move
        for dr,dc in [(-1,0),(1,0),(0,1),(0,-1)]:
            OPTS = []
            for r,c in P:
                OPTS.append([])
                if G[r+dr][c+dc]=='#':
                    OPTS[-1].append((r,c))
                if G[r-dr][c-dc]!='#':
                    OPTS[-1].append((r-dr,c-dc))
            for OP in itertools.product(*OPTS):
                yield OP

    def doBFS(start, steps, is_reversed):
        ANS = {}
        Q = deque([])
        Q.append((0,start))
        SEEN = set()
        while Q:
            d,P = Q.popleft()
            if d>steps:
                continue
            #if all(p in ends for p in P):
            #    g_ans = d
            #    break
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
            ANS[tuple(P)] = d

            if is_reversed:
                for OP in getPredecessors(tuple(P)):
                    Q.append((d+1, OP))
            else:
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
        return ANS

    S1 = doBFS(robots, 13, is_reversed=False)
    S2 = doBFS(list(ends), 8, is_reversed=True)
    best = None
    for k in S1:
        if k in S2:
            score = S1[k]+S2[k]
            if best is None or score<best:
                print(k, S1[k], S2[k])
                best = score
    print(best)
    #print(g_ans)
    #ans *= g_ans
print(ans)

