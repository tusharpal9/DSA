# 16. Deque (Double-Ended Queue)

> **⭐ Priority for my target (senior AI engineer roles): 🟡 SHOULD (1-2 days)**  
> **Focus on:** Monotonic deque for sliding window max, 0-1 BFS idea.  
> **Skip / later:** 2D deque windows, amortisation proofs.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Deque definition: insertion/deletion from both ends in O(1)
- Python `collections.deque` internals (doubly linked list of blocks — know why it beats `list` for queue ops)
- Deque as Stack, Deque as Queue (versatility)

### Intermediate
- **Monotonic Deque** for sliding window max/min (the #1 use case) — maintain deque of indices with decreasing/increasing values
- Deque for palindrome checking (pop from both ends and compare)
- 0-1 BFS using Deque (edges with weight 0 or 1 — push front for weight-0, push back for weight-1) — elegant alternative to Dijkstra for this special case

### Advanced
- Deque-based sliding window for 2D matrix problems (row/column max in a window)
- LRU Cache alternative implementation using deque (less optimal than DLL+HashMap, but good to compare tradeoffs)
- Deque in Dynamic Programming optimization (monotonic deque DP optimization — same family as Sliding Window Topic 8 extra-hard)

### Extra-Hard / Competitive
- 0-1 BFS applied to shortest path problems with binary edge weights (competitive programming staple)
- Deque-based amortized analysis proof (why monotonic deque push/pop is O(1) amortized overall, even though a single operation can pop many elements)

---

## 🌍 Best Resources
- 📄 [Python `collections.deque` docs](https://docs.python.org/3/library/collections.html#collections.deque) + [Real Python deque guide](https://realpython.com/python-deque/)
- 🎥 [Monotonic Deque tutorial — Errichto/NeetCode]
- 📘 [CP-Algorithms — 0-1 BFS](https://cp-algorithms.com/graph/01_bfs.html)

## 🧩 Curated Problems
**Easy/Medium**
`design-circular-deque` · `dota2-senate`

**Medium/Hard**
`sliding-window-maximum` (canonical monotonic deque problem) · `shortest-subarray-with-sum-at-least-k` · `jump-game-vi` (deque-optimized DP) · `constrained-subsequence-sum`

**Extra-Hard**
- 0-1 BFS shortest path on a graph with only 0/1 edge weights
- Maximum of all subarrays of size k in a 2D matrix (row-wise then column-wise deque application)

## ✅ Mastery Checklist
- [ ] Know exactly when to reach for `deque` over `list` in Python for performance
- [ ] Implemented monotonic deque sliding window max/min from scratch, O(n) amortized proof understood
- [ ] Solved 0-1 BFS problem at least once
