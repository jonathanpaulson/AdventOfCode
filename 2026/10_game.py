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

D = open('10.2').read().strip() #sys.stdin.read().strip()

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

    P = robots
    path = []
    while True:
        PS = set(P)
        print(PS)
        print(len(path), path)
        for r in range(R):
            row = []
            for c in range(C):
                if (r,c) in PS:
                    row.append('@')
                elif (r,c) in ends:
                    row.append('S')
                elif G[r][c]=='#':
                    row.append('#')
                else:
                    row.append('.')
            print(''.join(row))
        if all(p in ends for p in P):
            print(f'WINNER {len(path)=} {path=}')
            break
        S = input()
        for c in S:
            dr,dc = {'R': (0,1), 'L': (0,-1), 'U': (-1,0), 'D': (1,0)}[c]
            path.append(c)
            NP = []
            for r,c in P:
                rr,cc = r+dr,c+dc
                assert 0<=rr<R and 0<=cc<C
                if G[rr][cc]=='#':
                    NP.append((r,c))
                else:
                    NP.append((rr,cc))
            P = NP
print(ans)

