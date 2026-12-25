# 3. Array — Foundation Data Structure

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST**  
> **Focus on:** Kadane's, Dutch flag, merge intervals, prefix/suffix, quickselect. Core of NeetCode 150.  
> **Skip / later:** 2D Kadane, segment tree/BIT here (covered later if time allows).

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Static vs dynamic arrays, memory layout (contiguous), indexing O(1)
- Traversal, insertion/deletion at end/middle/beginning + their complexities
- 1D and 2D arrays; row-major vs column-major order

### Intermediate
- In-place operations (reverse, rotate by k — using reversal algorithm)
- Kadane's Algorithm (max subarray sum) — and its variants (max product subarray, circular subarray)
- Dutch National Flag algorithm (3-way partitioning — `sort-colors`)
- Moore's Voting Algorithm (majority element)
- Cyclic sort pattern (for "missing/duplicate number" problems)
- Merge intervals pattern
- Prefix/suffix array technique (bridges into Topic 9)

### Advanced
- In-place matrix transformations (rotate image, spiral traversal) — see also `12. Matrix/`
- Next Permutation algorithm (lexicographic ordering logic)
- Interval scheduling / merging with sweep-line thinking
- Boyer–Moore majority voting generalization (n/3 majority element)

### Extra-Hard / Competitive
- Segment tree / Fenwick tree (BIT) for range queries on arrays (bridge to Topic 22)
- Kadane's in 2D (max sum submatrix — O(n³) using prefix sums per column)
- Order statistics — Quickselect for Kth largest/smallest (O(n) average)
- Median maintenance with two heaps (streaming array) — bridges to Topic 18

---

## 🌍 Best Resources
- 🎥 **NeetCode 150 — Arrays & Hashing section**: https://neetcode.io/practice
- 📘 **Striver's A2Z Array sheet**: https://takeuforward.org/strivers-a2z-dsa-course/strivers-a2z-dsa-course-sheet-2
- 📘 CLRS Ch.2 (Sorting/Arrays intro), *Elements of Programming Interviews in Python* Ch.5 (Arrays)
- 🎥 Abdul Bari — Kadane's Algorithm explanation
- Paid: AlgoExpert "Arrays" module, Educative Grokking "Merge Intervals" & "Cyclic Sort" patterns

## 🧩 Curated Problems

**Easy**
`two-sum` · `best-time-to-buy-and-sell-stock` · `contains-duplicate` · `maximum-subarray` · `merge-sorted-array` · `remove-duplicates-from-sorted-array` · `majority-element` · `plus-one` · `move-zeroes` · `pascals-triangle`

**Medium**
`3sum` · `container-with-most-water` · `product-of-array-except-self` · `next-permutation` · `rotate-array` · `merge-intervals` · `insert-interval` · `non-overlapping-intervals` · `sort-colors` · `gas-station` · `jump-game` · `jump-game-ii` · `spiral-matrix` · `set-matrix-zeroes` · `rotate-image` · `subarray-sum-equals-k` · `kth-largest-element-in-an-array` · `find-minimum-in-rotated-sorted-array` (bridge to Searching)

**Hard**
`first-missing-positive` · `trapping-rain-water` · `median-of-two-sorted-arrays` · `sliding-window-maximum` (deque, bridge) · `candy` · `maximum-product-subarray`

**Extra-Hard / Competitive**
- Maximum sum rectangle in a 2D matrix (GfG) · Count inversions using merge sort · Longest consecutive subsequence with O(n) · Range Sum Query with updates → build Segment Tree/Fenwick Tree from scratch

## ✅ Mastery Checklist
- [ ] Solved 40+ array problems across all difficulty tiers
- [ ] Can implement Kadane's, Dutch Flag, Cyclic Sort, Next Permutation from memory
- [ ] Understand when array pattern should upgrade to Two Pointer/Sliding Window/Prefix Sum (topics 7-9)
