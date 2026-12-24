# F. Graph Theory — Notes in Simple English

> **What this chapter is about:** things (nodes) and connections (edges). Maps, social networks, the web, dependencies between tasks, knowledge graphs, even neural networks are graphs. This chapter is the maths foundation for folder [`19. Graph`](../../19.%20Graph/INDEX.md).

[⬅ Back to index](1.md)

---

## 1. Graph theory (the basic idea)

**What it is (simple):** a **graph** G = (V, E) is a set of **vertices** (nodes) and **edges** (links between them).
- **Degree** of a node = number of edges touching it.
- **Neighbours** = nodes directly connected to it.
- **Connected** graph = you can reach every node from every other node.

**Example:** cities (nodes) and roads (edges). "Can I drive from Pune to Delhi?" = "are these two nodes connected?" "Shortest route?" = shortest path.

**Why it matters:** around 15-20% of interview DSA problems are graph problems in disguise (grids, course prerequisites, word ladder, network delay). In AI: knowledge graphs, GraphRAG, recommendation (user-item graphs), agent workflows (LangGraph is literally a graph of steps).

**Remember it:** *"Dots and lines. Most 'hard' problems become easy once you see the graph."*

**Read more:**
- 📄 [Graph theory (Wikipedia)](https://en.wikipedia.org/wiki/Graph_theory)
- 🎥 [William Fiset — Graph Theory playlist (YouTube channel)](https://www.youtube.com/@WilliamFiset-videos)
- 📘 [MIT MCS book — "Graph Theory" chapters (free)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf)

---

## 2. Types of graphs (with examples)

| Type | Meaning | Real example |
|---|---|---|
| **Undirected** | edges go both ways | Facebook friendship |
| **Directed (digraph)** | edges have a direction | Twitter/X "follows", web links |
| **Weighted** | edges have a cost | road distances, network latency |
| **Unweighted** | all edges equal | "degrees of separation" |
| **Cyclic / Acyclic** | has / has no loop | — |
| **DAG** (directed acyclic graph) | directions, no cycles | course prerequisites, build systems, Airflow pipelines, a neural network's computation graph |
| **Tree** | connected, no cycles, n−1 edges | folder structure, org chart |
| **Bipartite** | nodes split into 2 groups, edges only across | users ↔ movies (recommendations), job ↔ candidate |
| **Complete** | every pair connected | — |
| **Sparse / Dense** | few / many edges | road map (sparse) vs fully connected layer (dense) |

**Why it matters:** the type tells you the algorithm: unweighted shortest path → **BFS**; weighted (no negative edges) → **Dijkstra**; DAG ordering → **topological sort**; "can we split into two groups?" → **bipartite check**.

**Remember it:** *"Ask 3 questions: directed? weighted? cycles? Then pick the algorithm."*

**Read more:**
- 📄 [Graph (discrete mathematics) — Wikipedia](https://en.wikipedia.org/wiki/Graph_(discrete_mathematics)) · [Directed acyclic graph](https://en.wikipedia.org/wiki/Directed_acyclic_graph) · [Bipartite graph](https://en.wikipedia.org/wiki/Bipartite_graph)
- 💻 Practice: [Course Schedule](https://leetcode.com/problems/course-schedule/) (DAG / cycle) · [Is Graph Bipartite?](https://leetcode.com/problems/is-graph-bipartite/) · [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/)

---

## 3. Graph representations

**What it is (simple):** how to store a graph in code.

| Representation | How | Space | Check edge u-v | Best for |
|---|---|---|---|---|
| **Adjacency list** | dict: node → list of neighbours | O(V + E) | O(degree) | most problems (sparse graphs) ✅ |
| **Adjacency matrix** | V×V grid, 1 if edge | O(V²) | O(1) | small/dense graphs |
| **Edge list** | list of (u, v, w) | O(E) | O(E) | Kruskal's MST, input format |

**Example:**
```python
from collections import defaultdict
edges = [(0, 1), (0, 2), (1, 2), (2, 3)]
graph = defaultdict(list)
for u, v in edges:          # undirected → add both ways
    graph[u].append(v)
    graph[v].append(u)
print(dict(graph))          # {0: [1, 2], 1: [0, 2], 2: [0, 1, 3], 3: [2]}
```
A **grid** is an implicit graph: each cell's neighbours are up/down/left/right — no need to build the list.

**Why it matters:** the first 3 lines of almost every graph solution are "build the adjacency list". An adjacency matrix is also exactly what **graph neural networks** and attention masks use.

**Remember it:** *"Default to adjacency list with `defaultdict(list)`."*

**Read more:**
- 📄 [Adjacency list (Wikipedia)](https://en.wikipedia.org/wiki/Adjacency_list) · [Adjacency matrix](https://en.wikipedia.org/wiki/Adjacency_matrix)
- 📄 [NetworkX docs (Python graph library — good for experiments)](https://networkx.org/documentation/stable/)
- 💻 Practice: [Clone Graph](https://leetcode.com/problems/clone-graph/) · [Number of Islands](https://leetcode.com/problems/number-of-islands/) (grid as graph)

---

## 4. Walks, trails, paths, cycles and circuits

**What it is (simple):** different kinds of "routes" through a graph.

| Term | Repeat nodes? | Repeat edges? | Ends where it started? |
|---|---|---|---|
| **Walk** | yes | yes | any |
| **Trail** | yes | **no** | any |
| **Path** | **no** | **no** | no |
| **Circuit** | yes | **no** | **yes** |
| **Cycle** | **no** (except start = end) | **no** | **yes** |

Famous special cases:
- **Euler path/circuit:** uses **every edge exactly once**. Exists if 0 or 2 nodes have odd degree. (The Königsberg bridges problem started graph theory in 1736.)
- **Hamiltonian path:** visits **every node exactly once** — much harder (NP-complete), related to the travelling salesman problem.

**Example:** drawing a house shape without lifting the pen and without re-tracing a line = finding an Euler path.

**Why it matters:** "detect a cycle" (deadlocks, circular dependencies, invalid course schedules), "shortest path" (maps, network routing), "Reconstruct Itinerary" (Euler path).

**Remember it:** *"Path = no repeats. Cycle = path that comes home. Euler = every edge once. Hamilton = every node once."*

**Read more:**
- 📄 [Path (graph theory) — Wikipedia](https://en.wikipedia.org/wiki/Path_(graph_theory)) · [Eulerian path](https://en.wikipedia.org/wiki/Eulerian_path) · [Hamiltonian path](https://en.wikipedia.org/wiki/Hamiltonian_path)
- 💻 Practice: [Reconstruct Itinerary](https://leetcode.com/problems/reconstruct-itinerary/) (Euler) · [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) (cycle + topological order) · [Network Delay Time](https://leetcode.com/problems/network-delay-time/) (shortest path)

---

## 5. Planar graphs and graph colouring

**What it is (simple):**
- **Planar graph:** can be drawn on paper with **no edges crossing**. (Circuit boards, maps.)
- **Graph colouring:** give each node a colour so that **no two connected nodes share a colour**. The minimum number of colours needed is the **chromatic number**.
- **Four colour theorem:** any map (planar graph) can be coloured with **at most 4 colours**.
- **2-colourable = bipartite.**

**Example:** exam timetabling — subjects are nodes, connect two subjects if a student takes both. Colours = time slots. Minimum colours = minimum number of exam slots with no clashes.

**Why it matters:** scheduling and resource allocation (meeting rooms, register allocation in compilers, frequency assignment). In interviews it shows up as the bipartite check (2 colours) and "M-colouring" backtracking.

**Remember it:** *"Neighbours can't match colours. Maps need at most 4."*

**Read more:**
- 📄 [Planar graph (Wikipedia)](https://en.wikipedia.org/wiki/Planar_graph) · [Graph coloring (Wikipedia)](https://en.wikipedia.org/wiki/Graph_coloring) · [Four color theorem](https://en.wikipedia.org/wiki/Four_color_theorem)
- 💻 Practice: [Is Graph Bipartite?](https://leetcode.com/problems/is-graph-bipartite/) · [Possible Bipartition](https://leetcode.com/problems/possible-bipartition/) · [Flower Planting With No Adjacent](https://leetcode.com/problems/flower-planting-with-no-adjacent/)

---

## 6. Handshaking lemma

**What it is (simple):** the **sum of all node degrees = 2 × number of edges**, because every edge has two ends and is counted twice. Consequence: the number of nodes with **odd degree is always even**.

**Example:** at a party, 5 people each shake hands with 3 others? Sum of degrees = 15, which is odd → impossible! (You can't have 15/2 handshakes.)

```python
graph = {0: [1, 2], 1: [0, 2], 2: [0, 1, 3], 3: [2]}
print(sum(len(n) for n in graph.values()) // 2)   # 4 edges
```

**Why it matters:** quick sanity checks (counting edges from an adjacency list = total length ÷ 2 for undirected graphs), complexity analysis (why BFS/DFS is O(V + E): you touch every adjacency entry once, and there are 2E of them), and Euler path conditions.

**Remember it:** *"Every handshake has two hands."*

**Read more:**
- 📄 [Handshaking lemma (Wikipedia)](https://en.wikipedia.org/wiki/Handshaking_lemma)
- 📘 [MIT MCS book — "Simple Graphs" chapter](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf)

---

## 📚 Whole-chapter resources
| Type | Resource | Why |
|---|---|---|
| 🎥 Free | [William Fiset — Graph Theory (YouTube)](https://www.youtube.com/@WilliamFiset-videos) | Best algorithm-focused graph videos with code |
| 🎥 Free | Striver — Graph series (takeuforward, YouTube) | Interview-focused, very detailed |
| 📘 Free | [MIT *Mathematics for Computer Science*](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) | The theory side |
| 📘 Book | *Introduction to Graph Theory* — Richard Trudeau (Dover) | Short, friendly, cheap |
| 📄 Free | [CP-Algorithms — Graphs section](https://cp-algorithms.com/) | Algorithms with code |
| 💻 Practice | [LeetCode Graph tag](https://leetcode.com/tag/graph/) | Interview problems |

## ✅ Self-check
1. Course prerequisites: which type of graph, and which algorithm finds a valid order?
2. Adjacency list vs matrix for a graph with 1 million nodes and 3 million edges — which and why?
3. Difference between a path and a walk?
4. Can 7 people each be friends with exactly 3 others in the group? Why/why not?
5. Why is BFS O(V + E)?
