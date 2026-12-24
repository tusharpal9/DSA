# 17. Tree

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST**  
> **Focus on:** Traversals (recursive + iterative), BST ops, LCA, diameter, serialize/deserialize, tree DP basics. Know B+ tree concept for DB indexing.  
> **Skip / later:** Implementing AVL/Red-Black/B-trees, HLD, centroid decomposition.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Binary Tree terminology (root, leaf, height, depth, subtree)
- Traversals: Preorder, Inorder, Postorder (recursive + **iterative with stack** — both must be fluent), Level Order (BFS with queue)
- Tree properties: height/depth calculation, count nodes, check balanced

### Intermediate
- **Binary Search Tree (BST)**: insert, delete, search — O(log n) avg, O(n) worst (skewed)
- Validate BST, find kth smallest/largest in BST, BST iterator
- LCA (Lowest Common Ancestor) — BST version (simple) vs general Binary Tree version (recursive)
- Construct tree from traversals (preorder+inorder, postorder+inorder)
- Diameter of binary tree, path sum variants (root-to-leaf, any-path, max path sum)
- Symmetric tree, same tree, subtree of another tree
- Serialize/Deserialize binary tree

### Advanced
- **Self-Balancing Trees**: AVL Tree (rotations: LL, RR, LR, RL — know rotation logic cold), Red-Black Tree (concept + properties, used in `TreeMap`/C++ `std::map`/Linux kernel scheduler)
- **Segment Tree** — range queries (sum/min/max) + point/range update, build in O(n), query/update O(log n) — bridges to Topic 9/22
- **Fenwick Tree (BIT)** — see Topic 9
- **Trie** — see Topic 10, but also as a tree structure topic
- B-Tree / B+ Tree — used in databases and file systems (index structures) — **highly relevant, mention your DB/Data Engineering background here**
- Binary Indexed Tree of Trees / Merge Sort Tree (2D range queries)

### Extra-Hard / Competitive
- **Heavy-Light Decomposition** — path queries on trees in O(log² n) (competitive programming, optional, not needed for AI engineer interviews)
- **Lowest Common Ancestor with Binary Lifting** (O(log n) per query after O(n log n) preprocessing) — asked in advanced interviews
- Euler Tour + Segment Tree for subtree queries
- Persistent Segment Trees (version-controlled range queries) — very advanced, shows elite depth if you can discuss it
- Splay Trees (self-adjusting BST, amortized O(log n))

---

## 🌍 Best Resources
- 🎥 **NeetCode — Trees playlist** (full coverage, very clean)
- 📘 Striver's Tree series: https://takeuforward.org/binary-tree/binary-tree-data-structure/
- 📘 CLRS Ch.12 (BST), Ch.13 (Red-Black Trees), Ch.18 (B-Trees) — the definitive references
- 🎥 [William Fiset — Data Structures playlist](https://www.youtube.com/playlist?list=PLDV1Zeh2NRsB6SWUrDFW2RmDotAfPbeHu) (Trees, Segment Trees, Fenwick Trees, Union-Find — excellent depth)
- 📘 [CP-Algorithms — Tree section](https://cp-algorithms.com/#trees) (LCA, HLD, Euler tour)
- Paid: Educative "Grokking the Coding Interview: Tree BFS/DFS patterns", AlgoExpert Trees module

## 🧩 Curated Problems
**Easy**
`maximum-depth-of-binary-tree` · `same-tree` · `invert-binary-tree` · `subtree-of-another-tree` · `symmetric-tree` · `balanced-binary-tree` · `minimum-depth-of-binary-tree` · `path-sum`

**Medium**
`binary-tree-level-order-traversal` · `binary-tree-zigzag-level-order-traversal` · `validate-binary-search-tree` · `kth-smallest-element-in-a-bst` · `lowest-common-ancestor-of-a-binary-search-tree` · `lowest-common-ancestor-of-a-binary-tree` · `binary-tree-right-side-view` · `construct-binary-tree-from-preorder-and-inorder-traversal` · `path-sum-ii` · `flatten-binary-tree-to-linked-list` · `count-good-nodes-in-binary-tree` · `diameter-of-binary-tree`

**Hard**
`binary-tree-maximum-path-sum` · `serialize-and-deserialize-binary-tree` · `recover-binary-search-tree` · `binary-tree-cameras` · `vertical-order-traversal-of-a-binary-tree`

**Extra-Hard / Competitive**
- Implement a full Segment Tree class (build/query/update) supporting range sum + range min
- Implement AVL Tree with all 4 rotation cases from scratch
- LCA using Binary Lifting (O(log n) per query, O(n log n) preprocessing)
- Implement a basic B-Tree (insert + search) — connects to database indexing knowledge

## ✅ Mastery Checklist
- [ ] All 4 traversals (pre/in/post/level) fluent both recursive and iterative
- [ ] Implemented Segment Tree and BIT from scratch, no reference
- [ ] Can explain AVL rotations and Red-Black tree properties in an interview
- [ ] Understand B-Tree/B+Tree and why databases use them over BST (disk I/O / page-based access)
