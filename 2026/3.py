#!/snap/bin/pypy3
import sys
from collections import Counter
D = sys.stdin.read().strip()
G = [list(row) for row in D.splitlines()]
R = len(G)
C = len(G[0])

P = []
for r in range(R):
    for c in range(C):
        if G[r][c]=='#':
            P.append((r,c))
PS = set(P)

ans1 = 0
ans2 = 0
for p1 in P:
    for p2 in P:
        r0,c0 = p1
        r1,c1 = p2

        dr = r1-r0
        dc = c1-c0
        # (r1,c1) == r0+dr,c0+dc
        r2,c2 = r1+dc,c1-dr
        r3,c3 = r2-dr,c2-dc
        #r4,c4 = r3-dc,c3+dr

        #if r0<r1 and c0<c1 and (r0,c1) in PS and (r1,c0) in PS:
        #    ans += 1

        #if (r0,c0) == (1,1) and (r1,c1) == (1,4):
        #    print('X',r2,c2,r3,c3, (r2,c2) in PS, (r3,c3) in PS)

        if r0<=r1 and c0<c1 and (r2,c2) in PS and (r3,c3) in PS:
            if r0==r1:
                ans1 += 1
            ans2 += 1

print(ans1)
print(ans2)
