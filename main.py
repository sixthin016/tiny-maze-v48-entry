import os;
for entry in os.listdir('/input'):
    row = open('/input/'+entry).read();
    line = len(row.split(' ')[1]) + 1;
    queue = [row.find('E')];
    dist = [-(c>'#') for c in row];
    for node in queue:
        for nxt in node+1,node+line,node-line,node-1:
            if dist[nxt]<0:
                dist[nxt] = dist[node]+1;
                queue.append(nxt)
    print(dist[row.find('S')]+1,file = open('/output/'+entry,'w'));
