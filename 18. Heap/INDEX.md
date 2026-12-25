# 18. Heap / Priority Queue

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST**  
> **Focus on:** Top-K, k-way merge, two heaps (median of stream), Dijkstra's priority queue. Very common in AI/data roles.  
> **Skip / later:** Fibonacci/binomial heaps.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Binary Heap properties (complete binary tree, heap-order property)
- Min-Heap vs Max-Heap; array representation (parent = i//2, children = 2i+1, 2i+2)
- Insert (bubble-up) O(log n), Extract-min/max (bubble-down) O(log n), Build-heap O(n) (not O(n log n) — know the proof)
- Python `heapq` module (min-heap only — negate values for max-heap trick)

### Intermediate
- Kth largest/smallest element (heap of size k)
- Top K Frequent Elements (heap + hashmap combo)
- Merge K Sorted Lists/Arrays using heap
- Two-heap technique (max-heap for lower half + min-heap for upper half) → **Median of Data Stream**
- K Closest Points to Origin

### Advanced
- Heap-based greedy scheduling (Task Scheduler, Meeting Rooms II)
- **Dijkstra's Algorithm** using heap (priority queue) — O((V+E) log V) — bridges directly to Graph topic
- Indexed Priority Queue (supports decrease-key efficiently — needed for optimal Dijkstra/Prim's)
- D-ary heap (generalization of binary heap, better cache performance for some workloads)

### Extra-Hard / Competitive
- **Fibonacci Heap** — O(1) amortized decrease-key, O(log n) amortized extract-min (theoretical optimum for Dijkstra/Prim's — CLRS Ch.19, rarely implemented but frequently discussed in top-tier/research interviews)
- Leftist Heap / Skew Heap / Binomial Heap (mergeable heaps)
- Soft Heap (approximate heap, used in optimal MST algorithms)
- Median maintenance in a sliding window (heap + lazy deletion technique)

---

## 🌍 Best Resources
- 🎥 **NeetCode — Heap/Priority Queue playlist**
- 📘 CLRS Ch.6 (Heapsort/Heap basics), Ch.19 (Fibonacci Heaps — advanced)
- 🎥 [William Fiset — Priority Queue / Binary Heap deep-dive](https://www.youtube.com/watch?v=WCm3TqScBM8)
- 📘 Striver's Heap sheet: https://takeuforward.org/data-structure/heap-data-structure/
- Paid: Educative "Grokking the Coding Interview: Top K Elements pattern"

## 🧩 Curated Problems
**Easy**
`kth-largest-element-in-a-stream` · `last-stone-weight` · `relative-ranks`

**Medium**
`kth-largest-element-in-an-array` · `top-k-frequent-elements` · `k-closest-points-to-origin` · `task-scheduler` · `meeting-rooms-ii` · `ugly-number-ii` · `reorganize-string` · `single-threaded-cpu`

**Hard**
`find-median-from-data-stream` · `merge-k-sorted-lists` · `sliding-window-median` · `ipo`

**Extra-Hard**
- Implement a Fibonacci Heap (or study it deeply enough to explain decrease-key amortized O(1))
- Implement Dijkstra's using both a binary heap and (conceptually) a Fibonacci heap; compare complexities
- Design a data structure supporting insert/delete/getRandom/getMedian all efficiently

## ✅ Mastery Checklist
- [ ] Implement a binary heap (min & max) from scratch with array representation
- [ ] Solved Median of Data Stream with two-heap technique
- [ ] Implemented Dijkstra's algorithm using heapq
- [ ] Can explain why build-heap is O(n) not O(n log n)
