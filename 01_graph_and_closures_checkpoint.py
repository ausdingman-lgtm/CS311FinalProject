# RECONSTRUCTED DEVELOPMENT CHECKPOINT — graph/closure stage only.\n# This is an illustrative learning snapshot, not a timestamped work record.\n\n"""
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
    # Checkpoint 1: graph storage and closure filtering are implemented.
    # The shortest-path search is the next development step.
    raise NotImplementedError("Dijkstra is not implemented in this checkpoint.")


def campus_route(
    map_graph: Graph, src: Node, dest: Node
) -> Optional[Tuple[float, List[Node]]]:
    """Return the shortest route using the graph's current open connections."""
    # Checkpoint 1: connect the route entry point after Dijkstra is added.
    raise NotImplementedError("Campus routing is not implemented in this checkpoint.")
