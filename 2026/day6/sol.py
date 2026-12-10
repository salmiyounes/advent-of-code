import numpy as np
from scipy.sparse.csgraph import floyd_warshall


def parse(text: str) -> tuple[int, list[tuple[int, int, float]]]:
  edges: list[tuple[int, int, float]] = []
  max_node = 0

  for line in text.strip().splitlines():
    line = line.strip()
    if not line:
      continue
    source_s, targets_s = line.split("-")
    u = int(source_s)
    max_node = max(max_node, u)
    for target_s in targets_s.split(","):
      v = int(target_s)
      max_node = max(max_node, v)
      edges.append((u, v, 1.0))
      edges.append((v, u, 1.0))

  return max_node + 1, edges


def floyd_algorithm(
    n: int, edges: list[tuple[int, int, float]]
) -> np.ndarray:
  graph = np.full((n, n), np.inf, dtype=float)
  np.fill_diagonal(graph, 0.0)

  for u, v, w in edges:
    if w < graph[u, v]:
      graph[u, v] = w

  return floyd_warshall(csgraph=graph, directed=True)


def find_middle_light(dist: np.ndarray, active_nodes: set[int]) -> int:
  nodes = sorted(active_nodes)
  idx = np.ix_(nodes, nodes)
  sub = dist[idx]
  eccentricities = sub.max(axis=1)
  return nodes[int(np.argmin(eccentricities))]

if __name__ == "__main__":
  with open("input.txt", "r", encoding="utf-8") as f:
    text = f.read()
  n, edges = parse(text)
  active_nodes = {u for u, _, _ in edges}
  dist = floyd_algorithm(n, edges)
  print("part 01", find_middle_light(dist, active_nodes))