import glob
import sys
from collections import deque
for row in glob.glob('/input/*'):
    sys.stdout = open('out'.join(row.split('in')), 'w')
    for rows in open(row).read().split(' ')[1:]:
        value='\n'.join(rows.split('\n')[1:-1])
        line = value.find('\n') + 1
        dist = [-(rows > '#') for rows in value] + [0] * len(value)
        start = value.find('E')
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node - 1, node - line, node + line, node + 1:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[value.find('S')])