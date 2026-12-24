# DSA + System Design + ML System Design — Master Index
### Goal: interview-ready for senior AI engineer / data scientist roles at top global tech companies

## Overview
Every folder below now has its own **`INDEX.md`** with: concepts (basic → extra-hard), best free + paid resources, curated coding problems by difficulty, and a mastery checklist. This root file is your **navigation hub + 6-month roadmap**. Open each folder's `INDEX.md` for the deep content.

👉 **Tracking progress?** Use [`PROGRESS.md`](PROGRESS.md) (Month 1 checklist) + `_templates/solution_template.py` — create one `<slug>.py` file per problem inside its topic folder, then check it off in `PROGRESS.md`.

---

## 🗺️ 6-Month Roadmap (adjust pace as needed, ~15-20 hrs/week)

| Month | Focus | Folders |
|---|---|---|
| **1** | Rebuild fundamentals + core linear DS | `1. Logic Building`, `2. Complexities`, `3. Array`, `4. Searching`, `5. Sorting`, `6. Hashing` |
| **2** | Patterns + linear structures | `7. Two Pointer`, `8. Sliding Window`, `9. Prefix Sum`, `10. String`, `11. Recursion`, `13. Linked List`, `14. Stack`, `15. Queue`, `16. Deque` |
| **3** | Non-linear structures + start System Design | `12. Matrix`, `17. Tree`, `18. Heap`, `24. System Design` (LLD first) |
| **4** | Graphs + Greedy + start DP | `19. Graph`, `20. Greedy Algorithm`, `21. Dynamic Programming` (patterns 1-7) |
| **5** | Finish DP + Advanced DS + Other Algorithms + ML System Design | `21. Dynamic Programming` (patterns 8-13), `22. Advanced DS`, `23. Other Algorithms`, `25. ML System Design` |
| **6** | Mock interviews, gaps, CS fundamentals, behavioral, negotiation | `26. CS Fundamentals`, `27. Behavioral`, full mock interview loops (Pramp/interviewing.io), revisit weak topics |

Run `24. System Design` and `25. ML System Design` **in parallel** throughout, ~2-3 hrs/week each, starting Month 3 — these compound slowly and need long runway.

---

## 📑 Folder Index (click into each for full content)

### Core DSA
0. [`0.Test/`](0.Test/) — sandbox, not part of curriculum
1. [`1. Logic Building/INDEX.md`](1.%20Logic%20Building/INDEX.md) — programming fluency, discrete math, problem-solving warm-up
2. [`2. Learn about Complexities/INDEX.md`](2.%20Learn%20about%20Complexities/INDEX.md) — Big-O, Master Theorem, amortized analysis, P/NP
3. [`3. Array/INDEX.md`](3.%20Array/INDEX.md) — Kadane's, Dutch flag, cyclic sort, intervals
4. [`4. Searching Algorithms/INDEX.md`](4.%20Searching%20Algorithms/INDEX.md) — binary search + "search on answer" pattern
5. [`5. Sorting Algorithm/INDEX.md`](5.%20Sorting%20Algorithm/INDEX.md) — all classic sorts, Timsort, external sorting
6. [`6. Hashing/INDEX.md`](6.%20Hashing/INDEX.md) — hashmaps, LRU/LFU cache, consistent hashing, Bloom filters
7. [`7. Two Pointer Technique/INDEX.md`](7.%20Two%20Pointer%20Technique/INDEX.md)
8. [`8. Window Sliding Technique/INDEX.md`](8.%20Window%20Sliding%20Technique/INDEX.md)
9. [`9. Prefix Sum Technique/INDEX.md`](9.%20Prefix%20Sum%20Technique/INDEX.md) — incl. Fenwick Tree intro
10. [`10. String/INDEX.md`](10.%20String/INDEX.md) — KMP, Z-algorithm, Rabin-Karp, Manacher's, Trie, Aho-Corasick
11. [`11. Recursion/INDEX.md`](11.%20Recursion/INDEX.md) — backtracking template, subsets/permutations/N-Queens
12. [`12. Matrix/INDEX.md`](12.%20Matrix/INDEX.md) — grid as graph, BFS/DFS/Union-Find/A* on grids
13. [`13. Linked List/INDEX.md`](13.%20Linked%20List/INDEX.md) — LRU/LFU cache, cycle detection, skip list
14. [`14. Stack/INDEX.md`](14.%20Stack/INDEX.md) — monotonic stack, histogram, calculator, expression parsing
15. [`15. Queue/INDEX.md`](15.%20Queue/INDEX.md) — BFS, multi-source BFS, circular queue
16. [`16. Deque/INDEX.md`](16.%20Deque/INDEX.md) — monotonic deque, 0-1 BFS
17. [`17. Tree/INDEX.md`](17.%20Tree/INDEX.md) — BST, AVL/Red-Black, Segment Tree, B-Tree, HLD
18. [`18. Heap/INDEX.md`](18.%20Heap/INDEX.md) — priority queue, Dijkstra's, Fibonacci heap
19. [`19. Graph/INDEX.md`](19.%20Graph/INDEX.md) — BFS/DFS/Union-Find/Dijkstra/Bellman-Ford/Floyd-Warshall/MST/Max-Flow
20. [`20. Greedy Algorithm/INDEX.md`](20.%20Greedy%20Algorithm/INDEX.md) — exchange argument, Huffman coding, matroids
21. [`21. Dynamic Programming/INDEX.md`](21.%20Dynamic%20Programming/INDEX.md) — all 13 DP patterns, the highest-leverage topic
22. [`22. Advanced Data Structure and Algorithms/INDEX.md`](22.%20Advanced%20Data%20Structure%20and%20Algorithms/INDEX.md) — Segment/Fenwick Tree, Sparse Table, Mo's, HLD, reservoir sampling
23. [`23. Other Algorithms/INDEX.md`](23.%20Other%20Algorithms/INDEX.md) — overview, see subfolders:
    - [`1.Bitwise Algorithms/INDEX.md`](23.%20Other%20Algorithms/1.Bitwise%20Algorithms/INDEX.md)
    - [`2.Backtracking Algorithm/INDEX.md`](23.%20Other%20Algorithms/2.Backtracking%20Algorithm/INDEX.md)
    - [`3.Divide and conquer/INDEX.md`](23.%20Other%20Algorithms/3.Divide%20and%20conquer/INDEX.md) — incl. FFT, Karatsuba, Strassen's
    - [`4.Branch and Bound/INDEX.md`](23.%20Other%20Algorithms/4.Branch%20and%20Bound/INDEX.md)
    - [`5.Geometric algorithms/INDEX.md`](23.%20Other%20Algorithms/5.Geometric%20algorithms/INDEX.md) — Convex Hull, KD-Tree, Sweep Line
    - [`5.Randomized algorithms/INDEX.md`](23.%20Other%20Algorithms/5.Randomized%20algorithms/INDEX.md) — Reservoir Sampling, MinHash, LSH (vector search!)

### Beyond Pure DSA (added for top-tier / senior-level rounds)
24. [`24. System Design/INDEX.md`](24.%20System%20Design/INDEX.md) — LLD (OOD, design patterns) + HLD (scaling, caching, consensus, real system designs)
25. [`25. ML System Design/INDEX.md`](25.%20ML%20System%20Design/INDEX.md) — RecSys, ranking, fraud detection, **RAG & LLM system design** (critical for 2025-26 AI Engineer market)
26. [`26. CS Fundamentals/INDEX.md`](26.%20CS%20Fundamentals/INDEX.md) — OS (GIL, concurrency, deadlock), DBMS (ACID, indexing, SQL), Networks, OOP/Python internals
27. [`27. Behavioral and Interview Prep/INDEX.md`](27.%20Behavioral%20and%20Interview%20Prep/INDEX.md) — STAR stories, leadership principles, comp negotiation (levels.fyi)

---

## 🎯 Quick Navigation Guide

### By Difficulty Level
- **Beginner**: `1. Logic Building` → `2. Complexities` → `3. Array`
- **Intermediate**: `4-11` (searching, sorting, hashing, patterns, string, recursion) → `12-16` (matrix, LL, stack, queue, deque)
- **Advanced**: `17. Tree`, `18. Heap`, `19. Graph`, `21. Dynamic Programming`
- **Extra-Hard / Top-10 differentiator**: `22. Advanced DS`, `23. Other Algorithms`, `24-25. System Design/ML System Design`

### By Technique
- **Pattern Matching**: `7. Two Pointer`, `8. Sliding Window`, `9. Prefix Sum`
- **Optimization**: `20. Greedy`, `21. Dynamic Programming`
- **Complex/Exhaustive Search**: `23. Other Algorithms` (Backtracking, D&C, Branch & Bound)
- **Randomness & Scale (your DS edge)**: `23.6 Randomized Algorithms`, `25. ML System Design`

### By Data Structure
- **Linear**: `3. Array`, `13. Linked List`, `14. Stack`, `15. Queue`, `16. Deque`
- **Hierarchical**: `17. Tree`, `18. Heap`
- **Non-Linear**: `19. Graph`
- **Specialized**: `6. Hashing`, `10. String`, `12. Matrix`, `22. Advanced DS`

### For Your AI/DS Background Specifically — Don't Skip These
- Consistent Hashing & Bloom Filters (`6. Hashing`)
- Reservoir Sampling, MinHash, LSH (`23.6 Randomized Algorithms`) — connects to vector search
- Strassen's/FFT (`23.3 Divide and conquer`) — connects to ML linear algebra
- KD-Tree (`23.5 Geometric algorithms`) — connects to KNN
- Full RAG/LLM system design (`25. ML System Design`) — your biggest differentiator vs pure-SDE candidates

---

## 📊 Complete Directory Tree

```
DSA/
├── 0.Test/
├── 1. Logic Building/            (INDEX.md ✅)
│   ├── 1.Concepts/
│   ├── 2.Basic Problems/
│   ├── 3.Easy Problems/
│   ├── 4.Medium Problems/
│   └── 5.Hard Problems/
├── 2. Learn about Complexities/   (INDEX.md ✅)
├── 3. Array/                      (INDEX.md ✅)
├── 4. Searching Algorithms/       (INDEX.md ✅)
├── 5. Sorting Algorithm/          (INDEX.md ✅)
├── 6. Hashing/                    (INDEX.md ✅)
├── 7. Two Pointer Technique/      (INDEX.md ✅)
├── 8. Window Sliding Technique/   (INDEX.md ✅)
├── 9. Prefix Sum Technique/       (INDEX.md ✅)
├── 10. String/                    (INDEX.md ✅)
├── 11. Recursion/                 (INDEX.md ✅)
├── 12. Matrix/                    (INDEX.md ✅)
│   └── Grid/
├── 13. Linked List/                (INDEX.md ✅)
├── 14. Stack/                      (INDEX.md ✅)
├── 15. Queue/                      (INDEX.md ✅)
├── 16. Deque/                      (INDEX.md ✅)
├── 17. Tree/                       (INDEX.md ✅)
├── 18. Heap/                       (INDEX.md ✅)
├── 19. Graph/                      (INDEX.md ✅)
├── 20. Greedy Algorithm/           (INDEX.md ✅)
├── 21. Dynamic Programming/        (INDEX.md ✅)
├── 22. Advanced Data Structure and Algorithms/  (INDEX.md ✅)
├── 23. Other Algorithms/           (INDEX.md ✅)
│   ├── 1.Bitwise Algorithms/       (INDEX.md ✅)
│   ├── 2.Backtracking Algorithm/   (INDEX.md ✅)
│   ├── 3.Divide and conquer/       (INDEX.md ✅)
│   ├── 4.Branch and Bound/         (INDEX.md ✅)
│   ├── 5.Geometric algorithms/     (INDEX.md ✅)
│   └── 5.Randomized algorithms/    (INDEX.md ✅)
├── 24. System Design/               (INDEX.md ✅ NEW)
├── 25. ML System Design/            (INDEX.md ✅ NEW)
├── 26. CS Fundamentals/             (INDEX.md ✅ NEW)
├── 27. Behavioral and Interview Prep/ (INDEX.md ✅ NEW)
├── README.md
└── INDEX.md (this file)
```

---

## 💡 How To Use This Resource
1. Follow the 6-month roadmap table above, folder by folder.
2. Inside each folder, read its `INDEX.md` top to bottom: concepts → resources → curated problems → checklist.
3. Solve problems **inside** each numbered folder (create solution files there) — keep one file per problem, named after the problem slug.
4. Check off the "Mastery Checklist" at the bottom of each `INDEX.md` before moving to the next folder.
5. Run `24. System Design` + `25. ML System Design` in parallel from Month 3 onward — don't leave them for the last month.
6. In the final month, do 8-10 timed mock interviews (Pramp/interviewing.io) mixing DSA + System Design + ML System Design + Behavioral.

---

**Total Topics Covered**: 27 major areas (23 DSA + 4 new: System Design, ML System Design, CS Fundamentals, Behavioral)
**Status**: Comprehensive, resource-linked, problem-curated learning path for top-10 global company prep
