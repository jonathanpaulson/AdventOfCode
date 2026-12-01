import sys
from collections import Counter
D = sys.stdin.read()
C = Counter()
p1 = 0
for line in D.splitlines():
    C[int(line)] += 1
C = sorted(C.items(), key=lambda kv: kv[1])
print(C[-1][0]*C[-2][0]*C[-3][0])
print(C[0][0]*C[1][0]*C[2][0])
