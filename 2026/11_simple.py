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

def toIntervals(S):
    ans = []
    start = None
    current = None
    for x in sorted(S):
        if current is None:
            start = x
            current = x
        elif x==current+1:
            current += 1
        elif x>current+1:
            ans.append((start, current))
            start = x
            current = x
    ans.append((start, current))
    return ans




# how many inputs produce 2026

L = D.splitlines()
print(len(L))

def preimages(x, line):
    if '+' in line:
        add = int(W[4])
        # OPT = acc + int(W[4])
        nx = x-add
    elif '-' in line:
        # OPT = X-acc
        X = int(W[2])
        nx = X-x

    if 'if' in line:
        # if OPT fails condition, that works
        # otherwise reverse the line and figure out if that would pass the condition
        threshold = int(W[-1])
        if '>' in line:
            condition = lambda y: y>threshold
        else:
            condition = lambda y: y<threshold
        ans = []
        if not condition(x):
            ans.append(x)
        if condition(nx):
            ans.append(nx)
        return ans
    else:
        return [nx]


OPT = {2026}
for i,line in enumerate(reversed(L)):
    W = line.split()
    N_OPT = []

    for x in OPT:
        pre_x = preimages(x, line)
        N_OPT.extend(pre_x)
    OPT = set(N_OPT)
    print(i, len(OPT), sorted(OPT)[:50])
    #assert sorted(OPT) == list(range(min(OPT), max(OPT)+1))
print(OPT)
