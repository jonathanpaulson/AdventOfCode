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

# how many inputs produce 2026

for start in range(1000):
    acc = start
    for line in D.splitlines():
        W = line.split()
        do_line = True
        if 'if' in line:
            if '>' in line:
                do_line = acc > int(W[-1])
            else:
                do_line = acc < int(W[-1])

        if do_line:
            if '+' in line:
                acc += int(W[4])
            elif '-' in line:
                acc = int(W[2])-acc
    print(acc)
