#!/snap/bin/pypy3
import sys
import math
from functools import cache
from collections import Counter, deque, defaultdict
D = sys.stdin.read().strip()

seed,start,length = D.splitlines()
seed = seed.removeprefix('Seed: ')
start = int(start.removeprefix('Password start: '))-1
length = int(length.removeprefix('Password length: '))
L = len(seed)

#S = seed
#for n in range(100):
#    S = S + ''.join(reversed(S[n:n+n+1]))
#print(S[:100])

def getNth(n):
    if n < L:
        return seed[n]
    # step produces characters L + (s-1)*s//2 .. L+(s-1)*s//2 + s
    # which is formed from reversed(S[s-1:s+s-1])
    s = math.isqrt(n-L)
    # s ~ sqrt(n)
    while not (L+(s-1)*s//2 <= n < L+s*(s+1)//2):
        s += 1
    assert L+(s-1)*s//2 <= n < L+s*(s+1)//2
    idx = n-L-(s-1)*s//2
    new_idx = s+s-2-idx
    #print(f'{n=} {s=} {idx=} {new_idx=}')
    ans = getNth(new_idx)
    #assert ans == S[n], f'{ans=} {n=} {S[n]=}'
    return ans

def getPassword(start_offset):
    ans = []
    for i in range(length):
        ans.append(getNth(start+start_offset+i))
    return ''.join(ans)
print(getPassword(0))
print(getPassword(100_000_000_000_000))
