# 20. Greedy Algorithms

> **⭐ Priority for my target (senior AI engineer roles): 🟡 SHOULD**  
> **Focus on:** Intervals, jump game, gas station, task scheduling, Huffman idea.  
> **Skip / later:** Matroid theory, exchange-argument proofs.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Greedy choice property + optimal substructure — **when greedy actually works** (must be able to prove/justify, not just apply)
- Activity Selection Problem (classic intro greedy)
- Fractional Knapsack (vs 0/1 Knapsack which needs DP — know the distinction cold)

### Intermediate
- Interval scheduling: merge intervals, non-overlapping intervals, minimum arrows to burst balloons
- Job Sequencing with Deadlines
- Huffman Coding (greedy + priority queue — also a compression algorithm, relevant to Data Engineering)
- Gas Station (circular greedy feasibility)
- Candy distribution problem (two-pass greedy)

### Advanced
- Greedy + heap combos: Task Scheduler, Meeting Rooms II, IPO (Maximize capital)
- Greedy proof techniques: **Exchange Argument** and **Matroid theory basics** (why greedy works for MST — Kruskal's/Prim's connect here) — asked in top-tier/research-oriented interviews to test theoretical depth
- Greedy on graphs: Prim's & Kruskal's MST are greedy algorithms — revisit from a "why greedy is optimal here" lens
- Jump Game series (greedy reachability)

### Extra-Hard / Competitive
- Matroid intersection theory (why greedy is provably optimal for certain problem classes — graduate-level, but a strong signal of depth if you can discuss it)
- Greedy approximation algorithms for NP-Hard problems (e.g., greedy Set Cover gives O(log n) approximation, greedy Vertex Cover gives 2-approximation)
- Online algorithms & competitive ratio (greedy in streaming/online settings — relevant to real-time ML systems)

---

## 🌍 Best Resources
- 🎥 **NeetCode — Greedy playlist**
- 📘 Striver's Greedy sheet: https://takeuforward.org/greedy/greedy-algorithms
- 📘 CLRS Ch.16 (Greedy Algorithms — Huffman coding, Matroids theory section 16.4)
- 🎥 [Abdul Bari — Greedy Algorithms (Activity Selection, Huffman, Fractional Knapsack)]
- 📘 *Algorithm Design* — Kleinberg & Tardos, Ch.4 (Greedy Algorithms, exchange argument proofs — best theoretical treatment)

## 🧩 Curated Problems
**Easy**
`assign-cookies` · `lemonade-change` · `best-time-to-buy-and-sell-stock-ii`

**Medium**
`jump-game` · `jump-game-ii` · `gas-station` · `partition-labels` · `merge-intervals` · `non-overlapping-intervals` · `minimum-number-of-arrows-to-burst-balloons` · `task-scheduler` · `hand-of-straights` · `valid-parenthesis-string` · `meeting-rooms-ii`

**Hard**
`candy` · `merge-triplets-to-form-target-triplet` · `ipo` · `minimum-cost-to-hire-k-workers`

**Extra-Hard**
- Huffman Encoding — full implementation (build tree from frequency table, generate codes, encode/decode a string)
- Greedy Set Cover approximation algorithm implementation
- Prove (on paper) why Kruskal's greedy edge-picking gives a valid MST using the cut property

## ✅ Mastery Checklist
- [ ] Can articulate the exchange-argument proof for at least 2 greedy algorithms
- [ ] Know precisely when greedy fails and DP is required (e.g., 0/1 Knapsack vs Fractional Knapsack)
- [ ] Implemented Huffman Coding end-to-end
