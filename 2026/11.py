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

# [-10,10] [3,5] -> [-10,10]
def condense(I):
    ans = []
    start, end = (None, None)
    for s,e in sorted(I):
        if start is None:
            start, end = s,e
        elif s>end+1:
            ans.append((start,end))
            start,end = s,e
        else:
            end = max(end, e)
    if start is not None:
        ans.append((start,end))
    return ans

def getSize(I):
    # [s,s+1,...,e] has e-s+1 numbers in it
    ans = 0
    for s,e in I:
        ans += e-s+1
    return ans


def cutInterval(thresholds, s, e):
    thresholds = sorted([t for t in thresholds if s<=t<=e])
    ans = []
    start = s
    for t in thresholds:
        ans.append((start, t))
        start = t+1
    if start<=e:
        ans.append((start, e))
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


OPT = [(2026,2026)]
NAIVE = {2026}
for i,line in enumerate(reversed(L)):
    W = line.split()
    N_OPT = []
    
    thresholds = []
    if 'if' in line:
        threshold = int(W[-1])
        for dt in [-1,0,1]:
            thresholds.append(threshold+dt)
        if '+' in line:
            add = int(W[4])
            for t1 in [threshold-add, threshold+add]:
                for dt in [-1,0,1]:
                    thresholds.append(t1+dt)
        elif '-' in line:
            X = int(W[2])
            for t1 in [X-threshold, X+threshold]:
                for dt in [-1,0,1]:
                    thresholds.append(t1+dt)
    thresholds = set(thresholds)
    print(line, sorted(thresholds))

    #NEW_NAIVE = []
    #for x in NAIVE:
    #    NEW_NAIVE.extend(preimages(x, line))
    #NAIVE = set(NEW_NAIVE)

    to_check = []
    for s,e in OPT:
        assert s<=e
        to_check.extend(cutInterval(thresholds, s, e))

    for s,e in to_check:
        pre_s = preimages(s, line)
        pre_e = preimages(e, line)
        for ps, pe in zip(pre_s, pre_e):
            N_OPT.append((min(ps,pe),max(ps,pe)))
        print(f'{i=} {(s,e)=} {pre_s=} {pre_e=}')
    OPT = condense(N_OPT)
    #print(sorted(NAIVE))
    print(f'{i=} {getSize(OPT)=} {len(OPT)=} {OPT=}')
    #assert getSize(OPT) == len(NAIVE), f'{len(NAIVE)=} {getSize(OPT)=} {sorted(NAIVE)=}'
    #print(i, len(OPT), sorted(OPT)[:50])
    #assert sorted(OPT) == list(range(min(OPT), max(OPT)+1))
print(getSize(OPT))
