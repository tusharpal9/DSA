# 5. Sorting Algorithms

> **⭐ Priority for my target (senior AI engineer roles): 🟡 SHOULD (3-4 days)**  
> **Focus on:** Merge sort, quick sort, heap sort, quickselect, counting sort, custom comparators, Timsort at a high level.  
> **Skip / later:** Sorting networks, sample sort, implementing bubble/selection more than once.

## 📚 Concepts (Basic → Extra-Hard)

### Basic (implement from scratch, know complexity + stability of each)
| Algorithm | Time (avg) | Time (worst) | Space | Stable? |
|---|---|---|---|---|
| Bubble Sort | O(n²) | O(n²) | O(1) | Yes |
| Selection Sort | O(n²) | O(n²) | O(1) | No |
| Insertion Sort | O(n²) | O(n²) | O(1) | Yes |

### Intermediate
| Algorithm | Time (avg) | Time (worst) | Space | Stable? |
|---|---|---|---|---|
| Merge Sort | O(n log n) | O(n log n) | O(n) | Yes |
| Quick Sort | O(n log n) | O(n²) | O(log n) | No |
| Heap Sort | O(n log n) | O(n log n) | O(1) | No |

- Quick Sort optimizations: median-of-three pivot, randomized pivot, 3-way partitioning (Dutch flag) for duplicates
- Merge Sort applications: counting inversions, external sorting (huge datasets that don't fit in memory)

### Advanced
- **Non-comparison sorts**: Counting Sort O(n+k), Radix Sort O(d·(n+k)), Bucket Sort — know when input constraints make these strictly better than O(n log n)
- Stability — why it matters (multi-key sorting, e.g., sort by (dept, salary))
- Hybrid sorts: **Timsort** (Python's built-in `sort()`/`sorted()` — actually asked "how does Python sort work internally?" in top interviews), **Introsort** (C++ STL)
- Sorting linked lists (merge sort is optimal — O(1) extra space possible)

### Extra-Hard / Competitive
- External sorting / k-way merge for data too large for RAM (relevant to your Data Engineering background!)
- Sorting networks (bitonic sort — parallel sorting, GPU-relevant, good for AI Engineer interviews on parallelism)
- Sample sort / Parallel merge sort (distributed sorting — relevant if interviewing at data infra-heavy companies)

---

## 🌍 Best Resources
- 🎥 **Abdul Bari — Sorting Algorithms Playlist** (best visual/intuition build, all algorithms)
- 📘 CLRS Ch.6,7,8 (Heapsort, Quicksort, Sorting in Linear Time) — the authoritative treatment
- 🎥 [MIT 6.006 — Sorting lectures](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)
- 📄 [Timsort explained (Python source deep-dive)](https://github.com/python/cpython/blob/main/Objects/listsort.txt) — skim the idea (runs + merging); you only need a high-level explanation
- Paid: AlgoExpert Sorting module, Educative "Sorting Algorithms" course

## 🧩 Curated Problems
**Easy/Medium**
`merge-sorted-array` · `sort-colors` · `kth-largest-element-in-an-array` (via quickselect) · `sort-list` (merge sort on LL) · `largest-number` (custom comparator) · `merge-intervals` · `h-index`

**Hard**
`count-of-smaller-numbers-after-self` (merge sort + BIT) · `reverse-pairs` · Count Inversions (GfG/classic) · `maximum-gap` (radix/bucket sort, O(n) required)

**Extra-Hard**
- Implement external merge sort for a file bigger than RAM (design problem, asked at infra companies)
- Implement your own stable O(n log n) sort without using built-ins, then benchmark vs Timsort

## ✅ Mastery Checklist
- [ ] Implement all 6 classic sorts from scratch, no reference
- [ ] Explain why QuickSort worst case is O(n²) and how randomization fixes it in expectation
- [ ] Know exactly when to use Counting/Radix/Bucket sort over comparison sorts
- [ ] Can explain Timsort at a high level (merge of insertion sort + merge sort, "runs")
