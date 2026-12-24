# 22. Advanced Data Structures & Algorithms

> **⭐ Priority for my target (senior AI engineer roles): ⚪ OPTIONAL**  
> **Focus on:** Only after folders 3-21 and 24-25 are on track. Union-Find and Trie are already covered in other folders.  
> **Skip / later:** Everything here unless a target company's tagged questions need it.

> This folder is your differentiator for **top 10 global companies / research-heavy AI roles**. Most candidates never study this — mastering it puts you in the top percentile.

## 📚 Topics to Master

### Advanced Data Structures
- **Segment Tree** (range sum/min/max/gcd, lazy propagation for range updates, persistent segment trees)
- **Fenwick Tree / Binary Indexed Tree (BIT)** (point update + range query, range update + range query variant, 2D BIT)
- **Disjoint Set Union (Union-Find)** — path compression + union by rank, with rollback (for offline algorithms), weighted DSU
- **Trie / Radix Trie** — autocomplete, IP routing (longest prefix match), XOR-Trie for max-XOR-pair problems
- **Sparse Table** — O(1) range min/max query (static array, no updates) using O(n log n) preprocessing — **RMQ problem**
- **Skip List** — probabilistic balanced structure (used in Redis)
- **Suffix Array + LCP Array** (Kasai's algorithm) — substring queries in O(log n)
- **Treap** (Tree + Heap — randomized BST with guaranteed expected O(log n))
- **Van Emde Boas Tree** (advanced — O(log log U) operations, very rarely asked but a strong depth signal)

### Advanced Algorithmic Techniques
- **Divide and Conquer** optimization (see also Topic 23.3)
- **Meet in the Middle** (split problem into two halves, e.g., subset-sum for n≤40)
- **Bitmask DP** (see Topic 21 extra-hard)
- **Mo's Algorithm** (offline query processing, sqrt decomposition for range queries, O((n+q)√n))
- **Sqrt Decomposition** (block-based array queries, alternative to segment tree for some problems)
- **Heavy-Light Decomposition** (tree path queries in O(log² n))
- **Centroid Decomposition** (tree divide-and-conquer, path/distance queries)
- **Persistent Data Structures** (persistent segment tree, persistent DSU — version history without full copy)
- **Randomized Algorithms**: Randomized QuickSort, Skip Lists, Reservoir Sampling — **especially relevant to your Data Science background**, know Reservoir Sampling cold (asked for streaming data sampling)
- **String matching automata**: Aho-Corasick (multi-pattern), Suffix Automaton

### Theoretical CS (optional, research-adjacent roles only)
- NP-Completeness reductions (be able to reduce a known NP-Complete problem to a new one)
- Approximation algorithms (for NP-Hard problems: Vertex Cover, TSP, Set Cover)
- Amortized analysis (aggregate/accounting/potential methods — see Topic 2)
- Randomized complexity classes (RP, BPP) — very advanced, optional but a great signal for research labs

---

## 🌍 Best Resources
- 🎥 **William Fiset — Data Structures Playlist** (segment trees, Fenwick trees, Union-Find, LCA, sparse tables — best free YouTube resource): https://www.youtube.com/playlist?list=PLDV1Zeh2NRsB6SWUrDFW2RmDotAfPbeHu
- 📘 **CP-Algorithms.com** — THE definitive free reference for every advanced structure above: https://cp-algorithms.com/
- 📘 **Competitive Programmer's Handbook** by Antti Laaksonen (free PDF, excellent for Mo's Algorithm, sqrt decomposition, advanced DP): https://cses.fi/book/book.pdf
- 📘 CLRS — Ch.14 (Augmenting Data Structures), Ch.19 (Fibonacci Heaps), Ch.21 (Union-Find)
- 🎥 **USACO Guide** (free, structured by difficulty, phenomenal for advanced topics): https://usaco.guide/
- Paid: *Competitive Programming 4* (Steven Halim) — the bible for ICPC/competitive-level depth, if you want to go extreme

## 🧩 Curated Problems
**Medium**
`range-sum-query-mutable` (Fenwick/Segment Tree) · `redundant-connection` (DSU) · `implement-trie-prefix-tree` · `design-add-and-search-words-data-structure` (Trie) · `maximum-xor-of-two-numbers-in-an-array` (XOR Trie)

**Hard**
`count-of-smaller-numbers-after-self` (BIT/Segment Tree) · `the-skyline-problem` (segment tree/sweep line) · `range-module` (segment tree with intervals) · `sliding-window-maximum` (revisit with sparse table/deque comparison)

**Extra-Hard / Competitive (practice on Codeforces/CSES/GfG)**
- Build Sparse Table for O(1) RMQ, compare with Segment Tree tradeoffs
- Implement DSU with rollback for offline dynamic connectivity
- Implement Mo's Algorithm for an offline range-query problem (e.g., number of distinct elements in range)
- Implement Heavy-Light Decomposition for path sum queries on a tree
- Reservoir Sampling — implement k-sample streaming selection (classic DS interview question)
- Meet-in-the-middle subset sum for n=40

## ✅ Mastery Checklist
- [ ] Implemented Segment Tree (with lazy propagation), Fenwick Tree, DSU (path compression + rank) — all from scratch
- [ ] Solved at least 10 problems requiring Sparse Table / Mo's Algorithm / HLD
- [ ] Can explain and implement Reservoir Sampling for streaming data
- [ ] Comfortable discussing NP-Completeness reductions in an interview
