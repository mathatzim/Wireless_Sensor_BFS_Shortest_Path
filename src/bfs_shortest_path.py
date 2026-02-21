"""
BFS shortest path on a directed graph (wireless sensor network example).

Run:
    python bfs_shortest_path.py --start 0 --end 4
"""

from __future__ import annotations
import argparse
from collections import deque
from typing import Dict, List, Optional


# The network of nodes presented using a dictionary
# The key is the node and the value is the list of nodes it can send data to.
GRAPH: Dict[str, List[str]] = {
    "0": ["1", "2"],
    "1": ["2"],
    "2": ["0", "3"],
    "3": ["4"],
    "4": [],
}


def bfs_shortest_path(graph: Dict[str, List[str]], start: str, end: str) -> Optional[List[str]]:
    """Return the shortest path from start -> end using BFS, or None if unreachable."""
    if start == end:
        return [start]

    visited = set()
    q = deque([[start]])

    while q:
        path = q.popleft()
        node = path[-1]

        if node in visited:
            continue
        visited.add(node)

        for neighbour in graph.get(node, []):
            new_path = list(path)
            new_path.append(neighbour)

            if neighbour == end:
                return new_path

            q.append(new_path)

    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="BFS shortest path on a wireless sensor network graph.")
    parser.add_argument("--start", required=True, help="Start node (e.g. 0)")
    parser.add_argument("--end", required=True, help="End node (e.g. 4)")
    args = parser.parse_args()

    path = bfs_shortest_path(GRAPH, str(args.start), str(args.end))
    if path is None:
        print("This path can not exist")
    elif len(path) == 1:
        print("Same Node")
    else:
        print("Shortest path = ", *path)


if __name__ == "__main__":
    main()
