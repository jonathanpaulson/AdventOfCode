#!/snap/bin/pypy3
import sys
from copy import deepcopy
import math
from functools import cache
from collections import Counter, deque, defaultdict

sys.setrecursionlimit(10**8)
D = sys.stdin.read().strip()

G = [list(row) for row in D.splitlines()]
R = len(G)
C = len(G[0])

EDGES_TO_CH = {
    frozenset({(-1,0),(1,0)}): '|',
    frozenset({(0,-1),(0,1)}): '-',
    frozenset({(1,0),(0,1)}): 'F',
    frozenset({(1,0),(0,-1)}): '7',
    frozenset({(-1,0),(0,1)}): 'L',
    frozenset({(-1,0),(0,-1)}): 'J',
}
CH_TO_EDGES = {v: k for k,v in EDGES_TO_CH.items()}

OK = set()
for edges,ch in EDGES_TO_CH.items():
    for dr,dc in edges:
        OK.add((ch,-dr,-dc))

def show(G):
    for r in range(R):
        row = []
        for c in range(C):
            row.append(G[r][c])
        print(''.join(row))


def forced_moves(G, sr, sc):
    changed_squares = set()
    Q = deque([(sr,sc)])
    for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        Q.append((sr+dr,sc+dc))
    while Q:
        r,c = Q.popleft()
        if 0<=r<R and 0<=c<C and G[r][c]=='.':
            definite = set()
            possible = set()
            for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                rr,cc = r+dr,c+dc
                if 0<=rr<R and 0<=cc<C: 
                    ch = G[rr][cc]
                    if ch=='.':
                        possible.add((dr,dc))
                    elif (ch,dr,dc) in OK:
                        definite.add((dr,dc))
            new_ch = None
            if len(definite) == 2:
                new_ch = EDGES_TO_CH[frozenset(definite)]
            elif len(definite | possible) == 2:
                new_ch = EDGES_TO_CH[frozenset(definite | possible)]
            if new_ch is not None:
                G[r][c] = new_ch
                changed_squares.add((r,c))
                for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    Q.append((r+dr,c+dc))
    return changed_squares

for r in range(R):
    for c in range(C):
        forced_moves(G,r,c)

def walk_path(G, r, c):
    S = set()
    while True:
        S.add((r,c))
        if G[r][c]=='.':
            return None
        assert G[r][c] in CH_TO_EDGES, f'{G[r][c]=}'
        edges = CH_TO_EDGES[G[r][c]]
        done = True
        for dr,dc in edges:
            rr,cc = r+dr,c+dc
            assert 0<=rr<R and 0<=cc<C
            if (rr,cc) not in S:
                done = False
                r,c = rr,cc
                break
        if done:
            return S

expected_len = 0
bad = 0
for r in range(R):
    row = []
    for c in range(C):
        row.append(G[r][c])
        if G[r][c]=='.':
            bad += 1
        if G[r][c]!='#':
            expected_len += 1
    print(''.join(row))
print(bad,140*140)

def is_good(G, changed_squares):
    for r,c in changed_squares:
        if G[r][c] in CH_TO_EDGES:
            path = walk_path(G, r, c)
            if path is not None:
                if len(path)==expected_len:
                    return True
                if len(path)<expected_len:
                    return False
    return None

for _ in range(30):
    for r in range(R):
        for c in range(C):
            if G[r][c]=='.':
                possible = set()
                for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    rr,cc = r+dr,c+dc
                    if 0<=rr<R and 0<=cc<C:
                        ch2 = G[rr][cc]
                        if ch2=='.' or (ch2,dr,dc) in OK:
                            possible.add((dr,dc))
                OPTS = set()
                for e1 in possible:
                    for e2 in possible:
                        K = frozenset({e1,e2})
                        if len(K)==2:
                            ch2 = EDGES_TO_CH[K]
                            G[r][c] = ch2
                            changed_squares = {(r,c)}
                            changed_squares |= forced_moves(G,r,c)
                            #print('='*80)
                            #print(r,c,ch2)
                            #show(G)
                            if is_good(G, changed_squares) is False:
                                pass
                            else:
                                OPTS.add(ch2)
                            for rr,cc in changed_squares:
                                #print(r,c)
                                G[rr][cc] = '.'
                            #show(G)
                            #print('='*80)
                if len(OPTS)==1:
                    G[r][c] = list(OPTS)[0]
                #print(r,c,OPTS)
    for r in range(R):
        for c in range(C):
            forced_moves(G,r,c)

bad = 0
for r in range(R):
    row = []
    for c in range(C):
        row.append(G[r][c])
        if G[r][c]=='.':
            bad += 1
    print(''.join(row))
print(bad,140*140)

assert False





best_len = 0

def f(r,c,S):
    global G
    global best_len
    if len(S) > best_len:
        best_len = len(S)
        print(f'{len(S)=} {expected_len=} {(r,c)=}')
    assert len(S)<expected_len
    ch = G[r][c]
    NS = S | {(r,c)}
    assert ch != '#'
    if ch in CH_TO_EDGES:
        edges = CH_TO_EDGES[ch]
        for dr,dc in edges:
            rr,cc = r+dr,c+dc
            assert 0<=rr<R and 0<=cc<C
            if (rr,cc)==(0,0) and len(NS)==expected_len:
                print('GOOD1')
                return True
            if (rr,cc) not in S:
                return f(rr,cc,NS)
    else:
        assert G[r][c]=='.'
        have = set()
        possible = set()
        for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            rr,cc = r+dr,c+dc
            if 0<=rr<R and 0<=cc<C:
                ch2 = G[rr][cc]
                if ch2=='.' or (ch2,dr,dc) in OK:
                    if (rr,cc) in S:
                        have.add((dr,dc))
                    else:
                        possible.add((dr,dc))

        assert len(have)==1, f'{have=} {(r,c)=} {S=} {possible=}'
        #print(f'{(r,c)=} {O[(r,c)]=}')
        #for ch2 in O[(r,c)]:
        for dr,dc in possible:
            print(f'TRYING {(r,c)=} {ch2=}')
            ch2 = EDGES_TO_CH[frozenset(have | {(dr,dc)})]
            G[r][c] = ch2
            changed_squares = forced_moves(G,r,c)
            changed_squares.add((r,c))
            verdict = is_good(G, changed_squares)
            if verdict is not None:
                if verdict is True:
                    print(f'GOOD3')
                    return True
            elif f(r+dr, c+dc, NS):
                return True
            print(f'TRY {(r,c)=} {ch2=} FAILED')
            for rr,cc in changed_squares:
                G[rr][cc] = '.'
            #G = old_G
        return False

f(0,0,set())

bad = 0
for r in range(R):
    row = []
    for c in range(C):
        row.append(G[r][c])
        if G[r][c]=='.':
            bad += 1
    print(''.join(row))
print(bad,140*140)



ans = 0
for r in range(R):
    for c in range(C):
        cost_rc = 1+r+1000*c
        costs = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
        ans += cost_rc * costs.get(G[r][c], 0)
print(ans)
