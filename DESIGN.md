# Design — USI Pathfinder

## Component overview

```text
                 CampusMap.py
          (waypoints, coordinates, edges)
                       |
                       v
                 Graph builder
                       |
                       v
                +-------------+
                |    Graph    |
                | adjacency   |<----> closed_edges
                +-------------+
                       |
                neighbors(node)
             (open edges only)
                       |
                       v
                +-------------+
                |  Dijkstra   |
                |  heapq      |
                +-------------+
                       |
                       v
                campus_route()
                       |
             (cost, ordered_path)
                       |
             +---------+---------+
             |                   |
             v                   v
       TestPathfinder.py     RunCampus.py
       behavior checks       daily schedules
                             closure / reopen
```

## Graph representation

`Graph.adjacency` is a dictionary. Each key is a waypoint, and its value is
a list of `(neighbor, weight)` pairs. Every connection is stored in both
directions because the campus connections are undirected. This makes it
straightforward to inspect the connections leaving any waypoint.

`add_node()` only creates a list when the node is not already present. It
therefore preserves connections if an existing node is added again.
`add_edge()` creates missing endpoint nodes and stores the connection in both
directions. It rejects negative weights because Dijkstra's algorithm depends
on nonnegative edge weights.

## Closures

`closed_edges` is a set of unordered endpoint pairs, represented by
`frozenset` values. It is kept separate from `adjacency`, so closing an edge
does not destroy the original campus map. `neighbors()` filters closed
connections out in either direction. `reopen_edge()` removes the pair from
the closure set and restores access to the original stored connection.

A route request calls `campus_route()`, which calls Dijkstra on the current
graph. Dijkstra obtains connections through `neighbors()`, so each new search
automatically respects the closures currently active. It does not modify the
base graph or previously returned path lists.

## Coordinates and schedule format

`CampusMap.py` supplies a `WAYPOINTS` dictionary mapping each waypoint name
to an `(x, y)` coordinate. These coordinates describe positions for a campus
map or possible visualization. They are not used to calculate travel time.
The `EDGES` list contains `(node_a, node_b, weight)` tuples. The weight is the
travel time in minutes.

The simulator represents a daily schedule as an ordered list of waypoint
names, such as `["RH1", "BEC", "LIB", "RH1"]`. Consecutive entries form a
route leg. The simulator asks `campus_route()` for each leg, so a closure
affects every leg searched while that closure is active.

## Shortest-path process

Dijkstra keeps the best known distance to each reached node and a parent
pointer for reconstructing the path. A min-heap selects the next node with
the smallest tentative distance. When a shorter route is found, the distance
and parent are updated and a new heap entry is pushed. Old heap entries are
skipped when popped if their distance no longer matches the best known
distance. Once the destination is removed from the heap with its current
best distance, the path is reconstructed by following parent pointers.
