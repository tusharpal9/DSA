# 4. Searching Algorithms

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST**  
> **Focus on:** One binary search template, rotated arrays, binary search on answer (koko, ship packages, split array).  
> **Skip / later:** Parallel binary search, interpolation/Fibonacci search.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Linear Search — O(n), when it's actually the right choice
- Binary Search — O(log n): iterative + recursive implementations; the classic "off-by-one" bug patterns to avoid

### Intermediate
- Binary Search on **answer space** (not just sorted arrays!) — huge interview pattern: "minimize the maximum" / "maximize the minimum" problems
- Binary Search on rotated sorted arrays (with/without duplicates)
- Search in 2D matrix (row+col sorted) — two variants (staircase search vs full binary search)
- Ternary search (for unimodal functions)
- Exponential search (unbounded/infinite array search)

### Advanced
- ✅ **The Binary Search Template** (lo, hi, while lo<hi, mid bias) — memorize one template and adapt it everywhere (see NeetCode's/Striver's unified template)
- Finding peak element, finding element in bitonic array
- Allocate minimum pages / split array largest sum / Aggressive cows (binary search on answer classics)

### Extra-Hard / Competitive
- Median of two sorted arrays in O(log(min(n,m))) — partition-based binary search (very tough, asked at some top product companies; attempt only after the Medium list is solid)
- Interpolation search, Fibonacci search (rare but shows depth)
- Parallel binary search / binary search with persistence (competitive programming territory)

---

## 🌍 Best Resources
- 🎥 **"Binary Search — the only template you need"** — NeetCode video + [Errichto's Binary Search on answer tutorial](https://www.youtube.com/watch?v=GU7DpgHINWQ)
- 📘 **Striver's Binary Search Playlist/Sheet**: https://takeuforward.org/binary-search/binary-search-series-for-beginners/
- 📘 CLRS Ch.2 (searching basics), *Competitive Programmer's Handbook* (Antti Laaksonen, free PDF) Ch.3
- 🎥 Abdul Bari — Binary Search + variants
- Paid: AlgoExpert "Searching" module; Educative "Modified Binary Search" pattern course

## 🧩 Curated Problems

**Easy**
`binary-search` · `search-insert-position` · `sqrtx` · `first-bad-version`

**Medium**
`find-first-and-last-position-of-element-in-sorted-array` · `search-a-2d-matrix` · `search-a-2d-matrix-ii` · `search-in-rotated-sorted-array` · `search-in-rotated-sorted-array-ii` · `find-minimum-in-rotated-sorted-array` · `find-peak-element` · `koko-eating-bananas` · `capacity-to-ship-packages-within-d-days`

**Hard**
`median-of-two-sorted-arrays` · `split-array-largest-sum` · `find-in-mountain-array` (paid) · Allocate Books/Painter's Partition (GfG classic)

**Extra-Hard**
- Kth element of two sorted arrays in O(log(m+n))
- Binary search on real-numbers/floating point (precision-based search, e.g., "minimize max distance to gas station")

## ✅ Mastery Checklist
- [ ] Can code bug-free binary search in under 2 minutes, iterative AND recursive
- [ ] Recognize "binary search on answer" pattern within 30 seconds of reading a problem
- [ ] Solved median-of-two-sorted-arrays without hints
