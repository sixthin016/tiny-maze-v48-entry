#!/usr/bin/env python3
"""A small program: read the input, solve the problem, print the answer.

Each function below takes plain values and returns plain values, so it can be
tested on its own. The input comes from standard input and the answer goes to
standard output; nothing else is read or written.
"""

from __future__ import annotations

import heapq
import itertools
import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
from dataclasses import dataclass, field
from functools import lru_cache, reduce
from typing import Dict, Iterable, Iterator, List, Optional, Sequence, Tuple


@dataclass
class Point:
    """A point on the plane, with integer coordinates."""

    x: int
    y: int

    def __add__(self, other: "Point") -> "Point":
        return Point(self.x + other.x, self.y + other.y)

    def distance(self, other: "Point") -> float:
        """Return the Euclidean distance to another point."""
        return math.hypot(self.x - other.x, self.y - other.y)


@dataclass
class Graph:
    """An undirected graph, as a list of neighbours for each node."""

    size: int
    edges: Dict[int, List[int]] = field(default_factory=lambda: defaultdict(list))

    def add_edge(self, a: int, b: int) -> None:
        self.edges[a].append(b)
        self.edges[b].append(a)

    def bfs(self, start: int) -> List[int]:
        """Return the distance from start to every node, or -1 where none is reachable."""
        dist = [-1] * self.size
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in self.edges[node]:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        return dist


for row in os.scandir('/input'):
    sys.stdout = open('out'.join(row.path.split('in')), 'w')
    for row in open(row.path).read().split(' ')[1:]:
        line = len(row.split()[1]) + 1
        start = row.find("E");
        dist = [-(row > '#') for row in row] + [0] * line
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node - 1, node - line, node + line, node + 1:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[row.find("S")])
