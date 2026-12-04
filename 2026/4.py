#!/snap/bin/pypy3
import sys
from collections import Counter
D = sys.stdin.read().strip()
#D = [''.join(D.split('\n'))]

def solve(S):
    for d in range(1,len(S)+1):
        ok = True
        HAVE = {i: set() for i in range(d)}
        for i in range(len(S)):
            HAVE[i%d].add(S[i])
        for k,vs in HAVE.items():
            vs.discard('?')
            if len(vs)>1:
                ok = False
        if ok:
            return d
    assert False

ans = 0
for line in D.splitlines():
    ans += solve(line)
print(ans)

print(solve(''.join(D.split('\n'))))
