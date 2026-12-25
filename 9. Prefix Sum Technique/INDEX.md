# 9. Prefix Sum Technique

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST**  
> **Focus on:** Prefix sum + hashmap (subarray sum = k), difference array, 2D prefix sum.  
> **Skip / later:** Fenwick tree / 2D BIT (optional, only after core topics).

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- 1D Prefix sum array construction and range sum query in O(1)
- Difference array (for O(1) range **update**, O(n) final reconstruction)

### Intermediate
- Prefix sum + HashMap for subarray-sum-equals-k style problems (count subarrays with given sum)
- 2D prefix sum (sub-matrix sum queries in O(1))
- Prefix XOR (for subarray XOR problems)
- Prefix product (with care for zeros) — relates to `product-of-array-except-self`

### Advanced
- Prefix sum + Binary Search (for problems needing sum + range constraint together)
- Prefix sum in circular arrays
- Weighted prefix sum for scheduling/interval problems

### Extra-Hard / Competitive
- Fenwick Tree (Binary Indexed Tree) as a **dynamic prefix sum** structure — O(log n) point-update + range-query (bridges to Topic 22, optional for AI engineer interviews)
- Segment Tree as generalized prefix-sum structure supporting range-min/max/gcd, not just sum
- 2D Binary Indexed Tree for dynamic 2D range sum queries

---

## 🌍 Best Resources
- 📘 [CP-Algorithms — Prefix Sum & BIT](https://cp-algorithms.com/data_structures/fenwick.html) — best rigorous reference
- 🎥 **NeetCode / Striver — Prefix Sum pattern videos**
- 🎥 [Errichto — Fenwick Tree tutorial](https://www.youtube.com/watch?v=CWDQJGaN1gY)
- 📄 [Fenwick Tree visualized (USACO guide)](https://usaco.guide/gold/PURS)

## 🧩 Curated Problems
**Easy**
`range-sum-query-immutable` · `running-sum-of-1d-array` · `find-pivot-index`

**Medium**
`subarray-sum-equals-k` · `product-of-array-except-self` · `continuous-subarray-sum` · `contiguous-array` (prefix + hashmap on 0/1) · `range-sum-query-2d-immutable` · `corporate-flight-bookings` (difference array)

**Hard**
`subarray-sums-divisible-by-k` · `maximum-size-subarray-sum-equals-k` · `count-of-range-sum` (merge sort/BIT) · `range-sum-query-mutable` (must implement Fenwick Tree / Segment Tree)

**Extra-Hard**
- Build a full Fenwick Tree class supporting point update + range sum, from scratch, no reference
- 2D BIT for dynamic sub-matrix sum with point updates
- K-th smallest element using BIT (order statistics tree)

## ✅ Mastery Checklist
- [ ] Can build prefix sum / difference array in O(n) instantly
- [ ] Implemented Fenwick Tree (BIT) from scratch, point update + range query
- [ ] Recognize prefix-sum-with-hashmap pattern for "subarray sum = k" style problems immediately
