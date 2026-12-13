# BFS shortest path
# rows are glued with '#' so walking off a row edge hits a wall, no bounds check needed
import os
from collections import deque
n = os.listdir('/input')[0]
t = open('/input/' + n).read().split()
t = t[1:]
o = ''
while t:
    r, c = map(int, t[:2])
    t = t[2:]
    w = c + 1
    s = '#'.join(t[:r]) + '#' * w
    t = t[r:]
    start, end = map(s.find, 'SE')
    dist = [-1] * len(s)
    dist[start] = 0
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nxt in (node + 1, node - 1, node + w, node - w):
            if s[nxt] != '#' and dist[nxt] == -1:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    o += f'{dist[end]}\n'
open(f'/output/{n[:-2]}out', 'w').write(o)
