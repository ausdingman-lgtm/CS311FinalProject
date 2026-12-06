# RECONSTRUCTED DEVELOPMENT CHECKPOINT — Dijkstra added; route wrapper pending.\n# This is an illustrative learning snapshot, not a timestamped work record.\n\n"""
Project 2: USI Pathfinder
Weighted, undirected campus graph and shortest-path routing.

The supplied CampusMap.py, RunCampus.py, and TestPathfinder.py are kept
unchanged. Edge closures are tracked separately from the base adjacency list.
"""

import heapq
from typing import Dict, List, Optional, Set, Tuple

Node = str
Edge = Tuple[Node, Node, float]


class Graph:
    """Weighted, undirected graph stored as an adjacency list."""

    def __init__(self) -> None:
        self.adjacency: Dict[Node, List[Tuple[Node, float]]] = {}
        self.closed_edges: Set[frozenset] = set()

    def add_node(self, node: Node) -> None:
        """Add a node without changing any edges already stored for it."""
        if node not in self.adjacency:
            self.adjacency[node] = []

    def add_edge(self, a: Node, b: Node, weight: float) -> None:
        """Add or update an undirected edge in both directions."""
        if weight < 0:
            raise ValueError("Dijkstra's algorithm requires nonnegative weights.")

        self.add_node(a)
        self.add_node(b)

        # Replace an existing connection instead of storing duplicate entries.
        self.adjacency[a] = [
            (neighbor, old_weight)
            for neighbor, old_weight in self.adjacency[a]
            if neighbor != b
        ]
        self.adjacency[b] = [
            (neighbor, old_weight)
            for neighbor, old_weight in self.adjacency[b]
            if neighbor != a
        ]
        self.adjacency[a].append((b, weight))
        self.adjacency[b].append((a, weight))

        # A newly added/replaced connection is available unless closed again.
        self.closed_edges.discard(frozenset((a, b)))

    def close_edge(self, a: Node, b: Node) -> None:
        """Close a connection without deleting it from the adjacency list."""
        self.closed_edges.add(frozenset((a, b)))

    def reopen_edge(self, a: Node, b: Node) -> None:
        """Make a previously closed connection available again."""
        self.closed_edges.discard(frozenset((a, b)))

    def neighbors(self, node: Node) -> List[Tuple[Node, float]]:
        """Return only currently open (neighbor, weight) connections."""
        if node not in self.adjacency:
            return []

        return [
            (neighbor, weight)
            for neighbor, weight in self.adjacency[node]
            if frozenset((node, neighbor)) not in self.closed_edges
        ]


def dijkstra(
    graph: Graph, start: Node, end: Node
) -> Optional[Tuple[float, List[Node]]]:
    """
    Find a minimum-travel-time route with a min-heap.

    Returns (cost, ordered_path), or None when the destination cannot
    be reached. The graph's current edge closures are respected.
    """
    if start not in graph.adjacency or end not in graph.adjacency:
        return None

    if start == end:
        return (0, [start])

    distances: Dict[Node, float] = {start: 0}
    parents: Dict[Node, Node] = {}
    priority_queue: List[Tuple[float, Node]] = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        # Ignore an older heap entry after a shorter route was discovered.
        if current_distance != distances.get(current_node):
            continue

        if current_node == end:
            path = [end]
            while path[-1] != start:
                path.append(parents[path[-1]])
            path.reverse()
            return (current_distance, path)

        for neighbor, weight in graph.neighbors(current_node):
            new_distance = current_distance + weight
            if new_distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_distance
                parents[neighbor] = current_node
                heapq.heappush(
                    priority_queue, (new_distance, neighbor)
                )

    return None


def campus_route(
    map_graph: Graph, src: Node, dest: Node
) -> Optional[Tuple[float, List[Node]]]:
    """Return the shortest route using the graph's current open connections."""
    # Checkpoint 2: route requests now use the shortest-path implementation.
    # This entry point is the final integration step.
    raise NotImplementedError("Campus route integration is not implemented in this checkpoint.")
