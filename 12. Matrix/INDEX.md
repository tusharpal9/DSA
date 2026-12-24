# 12. Matrix / Grid Algorithms

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST**  
> **Focus on:** Grid BFS/DFS, multi-source BFS, grid DP, Union-Find on grids.  
> **Skip / later:** 2D segment tree, matrix exponentiation, convex hull trick, A* (optional).

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- 2D array traversal patterns (row-wise, column-wise, diagonal)
- Rotate matrix 90° in-place (transpose + reverse trick)
- Spiral traversal, boundary traversal
- Set matrix zeroes (O(1) space trick using first row/col as markers)

### Intermediate
- Grid as implicit graph — 4-directional / 8-directional traversal
- **Flood Fill** / **BFS/DFS on grid** (number of islands, max area of island, flood fill)
- Multi-source BFS on grid (rotting oranges, walls and gates)
- Grid DP (unique paths, minimum path sum, dungeon game) — bridges to Topic 21

### Advanced
- Union-Find (Disjoint Set Union) applied to grid problems (number of islands II, most stones removed)
- Dijkstra's on grid (path with minimum effort, swim in rising water)
- Topological patterns on grid (surrounded regions using boundary DFS)
- A* search on grid (heuristic pathfinding) — very relevant for AI Engineer interviews (robotics/game AI adjacent)

### Extra-Hard / Competitive
- 2D Segment Tree / 2D BIT for dynamic range queries on matrix
- Matrix exponentiation for fast recurrence computation (e.g., Fibonacci in O(log n), used in some DP optimization problems)
- Sparse matrix representations & operations (relevant to ML background — connects to your DS/AI work directly)
- Convex hull trick / geometry-grid hybrid problems (bridge to Topic 23.5)

---

## 🌍 Best Resources
- 🎥 **NeetCode — Graphs/Grid playlist** (grid problems are taught as graph problems): https://neetcode.io/practice
- 📘 Striver's Graph series covers Grid BFS/DFS extensively: https://takeuforward.org/graph/graph-data-structure-and-algorithms/
- 🎥 [Abdul Bari / William Fiset — Union Find, BFS/DFS visualized]
- 📄 [Red Blob Games — Introduction to A*](https://www.redblobgames.com/pathfinding/a-star/introduction.html) (best visual A* resource anywhere)

## 🧩 Curated Problems
**Easy**
`flood-fill` · `transpose-matrix` · `image-smoother` · `toeplitz-matrix`

**Medium**
`rotate-image` · `spiral-matrix` · `set-matrix-zeroes` · `number-of-islands` · `max-area-of-island` · `word-search` · `unique-paths` · `unique-paths-ii` · `minimum-path-sum` · `rotting-oranges` · `surrounded-regions` · `pacific-atlantic-water-flow` · `01-matrix`

**Hard**
`dungeon-game` · `swim-in-rising-water` · `path-with-minimum-effort` · `cherry-pickup` · `number-of-islands-ii` (Union-Find, paid on LC but well documented on GfG)

**Extra-Hard**
- Implement A* pathfinding with Manhattan/Euclidean heuristic on a grid with obstacles
- Sparse matrix multiplication (`sparse-matrix-multiplication`) — connects to your ML linear algebra background
- Matrix exponentiation to solve linear recurrence in O(log n)

## ✅ Mastery Checklist
- [ ] Comfortable treating any grid as an implicit graph and choosing BFS/DFS/Union-Find/Dijkstra appropriately
- [ ] Solved multi-source BFS problems (rotting oranges style) without hints
- [ ] Implemented A* search from scratch on a grid
