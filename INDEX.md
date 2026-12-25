# DSA + System Design + ML System Design — Master Index
### Goal: interview-ready for senior AI engineer / data scientist roles at top global tech companies

## Overview
Every folder below now has its own **`INDEX.md`** with: concepts (basic → extra-hard), best free + paid resources, curated coding problems by difficulty, and a mastery checklist. This root file is your **navigation hub + 6-month roadmap**. Open each folder's `INDEX.md` for the deep content.

## 🎯 Target & Ground Rules
- **Roles:** Senior / Lead AI Engineer, ML Engineer, Applied Scientist (LLM / GenAI focus)
- **Companies:** Big Tech India (Google, Microsoft, Amazon, NVIDIA), top product companies and GCCs (Atlassian, Uber, Databricks, Flipkart, Razorpay and similar), remote-first AI companies, New Zealand tech companies
- **Interview-ready date:** end of **April 2027** for DSA + system design. Start applying in **Month 3 (late Feb 2027)** — don't wait until everything is "done"
- **What a senior AI loop actually tests:** ~25% DSA · ~25% ML/LLM system design · ~15% ML coding (folder 28) · ~15% system design · ~20% project deep-dive + behavioral. Plan time in that ratio, not "DSA first, everything else later"
- **Priority tags:** every folder `INDEX.md` now starts with 🟢 MUST / 🟡 SHOULD / ⚪ OPTIONAL. Do all 🟢 first. ⚪ items are competitive-programming depth that AI engineer interviews almost never ask
- **Problem target:** ~200-250 quality problems (NeetCode 150 as the spine + company-tagged extras), each revised. Not 600 problems solved once
- **Language:** Python only

## 🔁 Daily System (this matters more than the plan)
- **Minimum day:** 1 problem + 1 commit (30 min). **Normal day:** 1.5-2 h. **Weekend:** 3-4 h (one design topic + revision)
- **Never miss twice:** a missed day is fine, two in a row is not
- **Revision (spaced repetition):** re-solve every problem on day 3, day 7 and day 21 without looking. Mark it 🔁 in `PROGRESS.md` if you needed hints
- **Timebox:** stuck for 25 min → read the hint/solution → write it yourself → schedule a re-solve
- **Sunday review (30 min):** fill the weekly table in `PROGRESS.md`, pick next week's problems

🔗 **Google Docs ↔ GitHub:** theory notes live in Google Drive "2 CR Plan", practice lives here. See [`SYNC.md`](SYNC.md) for which doc matches which folder.

👉 **Tracking progress?** Use [`PROGRESS.md`](PROGRESS.md) (Month 1 checklist) + `_templates/solution_template.py` — create one `<slug>.py` file per problem inside its topic folder, then check it off in `PROGRESS.md`.

---

## 🗺️ 6-Month Roadmap (24 Dec 2026 → 23 Jun 2027, ~12-15 hrs/week)

| Month | Dates | DSA focus (🟢 parts only) | Parallel track |
|---|---|---|---|
| **1** | 24 Dec – 23 Jan | `1. Logic Building` (1 week max), `2. Complexities`, `3. Array`, `4. Searching`, `6. Hashing`, `5. Sorting` (light) | `25. ML System Design`: read Chip Huyen ch. 1-3, 1 RAG design doc · `27`: draft 5 STAR stories |
| **2** | 24 Jan – 23 Feb | `7. Two Pointer`, `8. Sliding Window`, `9. Prefix Sum`, `10. String`, `11. Recursion`, `13. Linked List`, `14. Stack` (`15`/`16` light) | `28. AI-ML Coding`: classic ML from scratch · `25`: 2 design docs · update resume + LinkedIn |
| **3** | 24 Feb – 23 Mar | `17. Tree`, `18. Heap`, `12. Matrix` | `24. System Design` (HLD + AI-infra designs) · `28`: attention + MLP · **start applying + first mock interviews** |
| **4** | 24 Mar – 23 Apr | `19. Graph`, `21. DP` patterns 1-7, `20. Greedy` (light) | `24` + `25`: 1 mock design per week · `28`: tokenizer, sampling, mini RAG · real interviews start |
| **5** | 24 Apr – 23 May | `21. DP` pattern 8 + 10, revise weak topics, company-tagged problems | `26. CS Fundamentals` (GIL, asyncio, SQL, HTTP) · `28`: async/API round · 2 mocks per week |
| **6** | 24 May – 23 Jun | Revision only + timed mixed sets | Interviews, negotiation (`27`), buffer for life events. **⚪ folders `22`/`23` only if everything else is done** |

**Rules:**
- `25. ML System Design` runs from **Month 1**, not Month 5 — it's your biggest edge as an AI engineer.
- Mock interviews start in **Month 3**, not Month 6. One mock a week minimum from then on.
- If you fall behind, push dates and drop ⚪ items. Never drop revision or the parallel track.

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
27. [`27. Behavioral and Interview Prep/INDEX.md`](27.%20Behavioral%20and%20Interview%20Prep/INDEX.md) — STAR stories, project deep-dive, India/NZ/remote market notes, comp negotiation
28. [`28. AI-ML Coding Round/INDEX.md`](28.%20AI-ML%20Coding%20Round/INDEX.md) — **NEW**: implement attention, k-means, BPE tokenizer, mini RAG, async API calls from scratch

---

## 🎯 Quick Navigation Guide

### By Difficulty Level
- **Beginner**: `1. Logic Building` → `2. Complexities` → `3. Array`
- **Intermediate**: `4-11` (searching, sorting, hashing, patterns, string, recursion) → `12-16` (matrix, LL, stack, queue, deque)
- **Advanced**: `17. Tree`, `18. Heap`, `19. Graph`, `21. Dynamic Programming`
- **Senior-level differentiators (🟢)**: `24. System Design`, `25. ML System Design`, `28. AI-ML Coding Round`
- **Extra-Hard (⚪ optional)**: `22. Advanced DS`, most of `23. Other Algorithms`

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
- Full RAG/LLM system design, evaluation and agents (`25. ML System Design`) — your biggest differentiator vs pure-SDE candidates
- ML/LLM coding from scratch (`28. AI-ML Coding Round`) — attention, tokenizer, retrieval, async serving code
- Healthcare/regulated-domain design (PHI, audit, human review) from your Optum work — use it in every design round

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
├── 27. Behavioral and Interview Prep/ (INDEX.md ✅)
├── 28. AI-ML Coding Round/          (INDEX.md ✅ NEW)
├── README.md
└── INDEX.md (this file)
```

---

## 💡 How To Use This Resource
1. Follow the 6-month roadmap table above. Inside each folder, do 🟢 items first and skip ⚪ items.
2. Inside each folder, read its `INDEX.md` top to bottom: concepts → resources → curated problems → checklist.
3. Solve problems **inside** each numbered folder (create solution files there) — keep one file per problem, named after the problem slug.
4. Check off the "Mastery Checklist" at the bottom of each `INDEX.md` before moving to the next folder.
5. Run `25. ML System Design` from Month 1, `28. AI-ML Coding Round` from Month 2 and `24. System Design` from Month 3 — never leave them for the last month.
6. From Month 3, do at least 1 timed mock interview per week (Pramp / interviewing.io / a friend), rotating DSA → ML coding → System Design → ML System Design → Behavioral.
7. Revise every solved problem on day 3, 7 and 21 (see Daily System above).

---

**Total Topics Covered**: 28 areas (23 DSA + System Design, ML System Design, CS Fundamentals, Behavioral, AI-ML Coding Round)
**Status**: Comprehensive, resource-linked, problem-curated learning path for senior AI engineer roles at top product companies
