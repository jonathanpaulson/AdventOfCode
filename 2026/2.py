#!/snap/bin/pypy3
import sys
from collections import Counter
D = sys.stdin.read().strip()

S = 'roygbv'

p1 = 0
for c in D:
    p1 += 1
    while S[p1%len(S)] != c:
        p1 += 1
print(p1)


C = Counter(D)
i = 0
while True:
    best_c = None
    best_score = None
    for k,v in C.items():
        if v==0:
            continue
        j = i+1
        score = 1
        while S[j%len(S)]!=k:
            j += 1
            score += 1
        if best_score is None or score>best_score:
            best_score = score
            best_c = k
    if best_c is None:
        break
    i += best_score
    assert C[best_c] > 0
    C[best_c] -= 1
print(i)
