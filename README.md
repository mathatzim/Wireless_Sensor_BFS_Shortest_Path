# Wireless Sensor Network Reachability — BFS Shortest Path (Python)

This mini-project models a small **wireless sensor network** as a directed graph and uses **Breadth-First Search (BFS)** to find the **shortest path** (fewest hops) between two sensors/nodes.

In the coursework scenario, some sensors can forward data (routers) and others are receive-only. The goal is to determine whether a target sensor is reachable from a starting sensor and, if so, output the shortest path.

## What’s included
- `src/bfs_shortest_path.py` — BFS shortest-path implementation (CLI runnable)
- `docs/` — original report + slides

## Example behavior
- Shortest path from node **0** to node **4** is: `0 2 3 4` (node 1 is skipped).
- If a path does not exist (e.g., node **3** → node **0**), the program reports it as unreachable.

## Run
```bash
python src/bfs_shortest_path.py --start 0 --end 4
```

## Notes (BFS vs DFS)
BFS explores level-by-level (guarantees fewest edges in an unweighted graph), while DFS explores depth-first before backtracking.
The report includes a short comparison.
