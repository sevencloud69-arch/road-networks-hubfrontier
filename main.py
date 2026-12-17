# HUBFRONTIER — nearest-hub distances across up to 32 road networks.
# One multi-source Dijkstra per map: every hub enters the heap at distance
# 0, so the first time a node is settled its distance is to the nearest
# hub. Input is parsed as one flat integer stream (no per-line overhead).
from heapq import heappop, heappush
from os import listdir

name = next(f for f in listdir("/input") if f.endswith(".in"))
with open("/input/" + name, "rb") as fh:
    data = list(map(int, fh.read().split()))

pos = 0
maps = data[pos] if data else 0
pos += 1
lines = []
INF = 1 << 62
for _ in range(maps):
    nodes, roads, hubs = data[pos], data[pos + 1], data[pos + 2]
    pos += 3
    dist = [INF] * nodes
    heap = []
    for _ in range(hubs):
        hub = data[pos]
        pos += 1
        if dist[hub]:
            dist[hub] = 0
            heap.append((0, hub))
    adjacency = [[] for _ in range(nodes)]
    for _ in range(roads):
        u, v, w = data[pos], data[pos + 1], data[pos + 2]
        pos += 3
        adjacency[u].append((v, w))
    reachable = 0
    total = 0
    while heap:
        d, u = heappop(heap)
        if d != dist[u]:
            continue
        reachable += 1
        total += d
        for v, w in adjacency[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heappush(heap, (nd, v))
    lines.append(f"{reachable} {total}")

with open("/output/" + name[:-3] + ".out", "w") as fh:
    fh.write("\n".join(lines) + ("\n" if lines else ""))
