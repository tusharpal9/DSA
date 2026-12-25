# 19. Graph Algorithms

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST**  
> **Focus on:** BFS/DFS, topological sort, Union-Find, Dijkstra, cycle detection. Then MST and Bellman-Ford if time allows.  
> **Skip / later:** Max flow, Tarjan/bridges/articulation points, Floyd-Warshall proofs (optional).

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Representations: Adjacency Matrix vs Adjacency List (tradeoffs: space O(V²) vs O(V+E))
- Directed vs Undirected, Weighted vs Unweighted, Cyclic vs Acyclic
- BFS (shortest path in unweighted graph), DFS (recursive + iterative with explicit stack)
- Connected components (undirected graphs)

### Intermediate
- **Topological Sort** — Kahn's Algorithm (BFS, in-degree based) & DFS-based (finish-time stack)
- Cycle detection — undirected (Union-Find or DFS parent-tracking), directed (DFS with recursion-stack / colors: white-gray-black)
- **Union-Find (Disjoint Set Union)** — path compression + union by rank/size → near O(1) amortized (α(n) inverse Ackermann)
- Bipartite graph check (2-coloring via BFS/DFS)
- Number of provinces/connected components, graph valid tree check

### Advanced — Shortest Path Algorithms
- **Dijkstra's Algorithm** — single-source shortest path, non-negative weights, O((V+E) log V) with heap
- **Bellman-Ford Algorithm** — handles negative weights, detects negative cycles, O(V·E)
- **Floyd-Warshall Algorithm** — all-pairs shortest path, O(V³), DP-based
- **A\* Search** — heuristic-guided shortest path (bridges to AI/ML — used in game AI, robotics path planning)

### Advanced — MST & Others
- **Prim's Algorithm** & **Kruskal's Algorithm** — Minimum Spanning Tree, O(E log V)
- **Kosaraju's / Tarjan's Algorithm** — Strongly Connected Components (SCC), O(V+E)
- **Tarjan's Bridge & Articulation Point** algorithm (critical connections in a network)
- Word Ladder / Bidirectional BFS (meet-in-the-middle BFS optimization)

### Extra-Hard / Competitive
- **Max Flow — Ford-Fulkerson / Edmonds-Karp / Dinic's Algorithm** (network flow, O(VE²) / O(E√V) resp.) — optional, rarely asked in AI engineer interviews
- **Bipartite Matching** (Hopcroft-Karp algorithm) — job assignment, matching problems
- Johnson's Algorithm (all-pairs shortest path for sparse graphs with negative weights, combines Bellman-Ford + Dijkstra)
- Eulerian Path/Circuit (Hierholzer's Algorithm)
- Traveling Salesman Problem — DP with bitmasking O(n²·2ⁿ) (exact for small n), and heuristic approaches (nearest neighbor, 2-opt) — connects to optimization/AI
- Graph coloring (NP-Hard, backtracking + heuristics)
- Steiner Tree Problem, Minimum Cut (Karger's randomized algorithm)

---

## 🌍 Best Resources
- 🎥 **NeetCode — Graphs & Advanced Graphs playlists** (best structured free resource): https://neetcode.io/practice
- 📘 **Striver's Graph Series** (most comprehensive free Indian resource): https://takeuforward.org/graph/graph-data-structure-and-algorithms/
- 🎥 [William Fiset — Graph Theory Playlist](https://www.youtube.com/playlist?list=PLDV1Zeh2NRsDGO4--qE8yH72HFL1Km93P) (Union-Find, MST, SCC, Max Flow, Bridges — best depth on YouTube, free)
- 📘 CLRS Ch.20-26 (Graph algorithms — the authoritative treatment of everything above)
- 📘 [CP-Algorithms — Graph section](https://cp-algorithms.com/#graphs) (rigorous, competitive-programming grade)
- Paid: Educative "Grokking Graph Algorithms for Coding Interviews"; AlgoExpert Graphs module

## 🧩 Curated Problems
**Easy/Medium**
`number-of-islands` · `clone-graph` · `course-schedule` · `course-schedule-ii` · `pacific-atlantic-water-flow` · `number-of-connected-components-in-an-undirected-graph` · `graph-valid-tree` · `is-graph-bipartite` · `find-if-path-exists-in-graph`

**Hard**
`word-ladder` · `alien-dictionary` (topological sort on custom order) · `network-delay-time` (Dijkstra) · `cheapest-flights-within-k-stops` (Bellman-Ford variant) · `swim-in-rising-water` (Dijkstra/binary-search+DFS) · `redundant-connection` (Union-Find) · `min-cost-to-connect-all-points` (MST — Prim's/Kruskal's) · `critical-connections-in-a-network` (Tarjan's bridges)

**Extra-Hard / Competitive**
- Implement Floyd-Warshall for all-pairs shortest path
- Implement Ford-Fulkerson/Edmonds-Karp for Max Flow (`maximum-students-taking-exam`-style or classic max-flow problems on GfG/Codeforces)
- Traveling Salesman via DP+Bitmask (n ≤ 20)
- Implement Tarjan's SCC and Kosaraju's SCC, compare
- Bipartite Matching for a job-assignment problem (Hopcroft-Karp or simple augmenting path)

## ✅ Mastery Checklist
- [ ] Comfortable choosing BFS vs DFS vs Union-Find vs Dijkstra vs Bellman-Ford instantly based on problem constraints
- [ ] Implemented Dijkstra, Bellman-Ford, Floyd-Warshall, Prim's, Kruskal's, Union-Find (with path compression + rank) — ALL from scratch, no reference
- [ ] Implemented at least one Max-Flow algorithm end to end
- [ ] Can explain time complexity tradeoffs of every algorithm above in an interview setting
