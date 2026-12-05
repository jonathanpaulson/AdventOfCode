#!/snap/bin/pypy3
import sys
from collections import Counter, deque
D = sys.stdin.read().strip()

#D = '[9] [*9] [/2] [1->9] [oct] [bksp]'

#[/2] [*8] [3] [oct] [1->9] [4] [bksp] [0->9] [*6]
def do_button(x, button):
    if button.startswith('[/'):
        by = int(button[len('[/'):-1])
        return x//by
    elif button.startswith('[*'):
        by = int(button[len('[*'):-1])
        return x*by
    elif len(button)==3:
        by = int(button[1:-1])
        return x*10+by
    elif button == '[oct]':
        return int(oct(x)[2:])
    elif '->' in button:
        v1,v2 = button[1:-1].split('->')
        return int(str(x).replace(v1,v2))
    elif button == '[bksp]':
        return x//10
    else:
        assert False


buttons = D.split()
Q = deque([])
Q.append((0,0))
P1 = set()
P2 = set()
while Q:
    d,x = Q.popleft()
    if x in P2:
        continue
    if d<=3:
        P1.add(x)
    P2.add(x)
    for button in buttons:
        y = do_button(x, button)
        if len(str(y))<=4:
            Q.append((d+1, y))
print(sum(P1))
print(sum(P2))
