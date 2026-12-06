# Complexity Audit

Let **V** be the number of vertices (campus waypoints) and **E** be the
number of undirected edges (campus connections).

The graph uses an **adjacency list** because the campus map has relatively
few connections compared with all possible pairs of waypoints. The list
stores each undirected edge twice, once for each direction, so the graph
requires **O(V + E)** space. The separate closure set also requires at most
**O(E)** space because it can contain only closed connections.

Dijkstra uses a **min-heap** so it can efficiently select the unprocessed
node with the smallest tentative travel time. With an adjacency list and a
binary heap, one route search takes **O((V + E) log V)** time in the standard
bound. Each vertex can be finalized and each edge examined, while heap
insertions and removals cost logarithmic time. The distance and parent
dictionaries, along with the heap, require **O(V + E)** additional worst-case
space for a search.

The adjacency list is a good fit because it stores only connections that
exist. The min-heap avoids repeatedly scanning every vertex to find the next
closest one. Edge closures do not require rebuilding the graph: `neighbors()`
filters closed connections as Dijkstra explores the graph.
