import os
from collections import deque
for item in os.scandir('/input'):
    words = open(item.path).read().split()
    out = open(item.path.replace('in', 'out'), 'w')
    for _ in range(int(words.pop(0))):
        rows = int(words.pop(0))
        cols = int(words.pop(0))
        width = cols + 1
        flat = '#' * width + '#'.join(words[:rows]) + '#' * width
        words = words[rows:]
        dist = [-(value != '#') for value in flat]
        start = flat.find('E')
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node - 1, node - width, node + width, node + 1:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[flat.find('S')], file=out)
