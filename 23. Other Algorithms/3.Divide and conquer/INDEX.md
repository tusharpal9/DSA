# 23.3 Divide and Conquer

> **⭐ Priority for my target (senior AI engineer roles): ⚪ OPTIONAL**  
> **Focus on:** Merge sort, quickselect and count inversions (already in other folders). Know what FFT/Strassen are in one line.  
> **Skip / later:** Implementing FFT, Karatsuba, Strassen.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- The D&C paradigm: **Divide → Conquer (recurse) → Combine**
- Classic examples: Binary Search, Merge Sort, Quick Sort
- Recurrence relations for D&C algorithms + **Master Theorem** (all 3 cases — revisit Topic 2)

### Intermediate
- Counting Inversions using Merge Sort (combine step counts cross-inversions)
- Maximum Subarray via D&C (O(n log n) — compare with Kadane's O(n), know both)
- Closest Pair of Points (D&C geometry algorithm, O(n log n))
- Quickselect (D&C for Kth order statistic, O(n) average)

### Advanced
- Karatsuba Algorithm — fast multiplication of large numbers, O(n^1.585) instead of O(n²)
- Strassen's Matrix Multiplication — O(n^2.807) instead of naive O(n³) — **directly relevant to your ML/AI background** (matrix multiply is everywhere in deep learning)
- Fast Fourier Transform (FFT) — polynomial multiplication in O(n log n) — **extremely relevant for AI/Signal Processing background**, also appears in convolution operations
- D&C on trees (e.g., merge sort on linked lists, tree diameter via D&C)

### Extra-Hard / Competitive
- Convex Hull via D&C (O(n log n))
- Matrix exponentiation via D&C (fast recurrence computation)
- D&C optimization for DP (see Topic 21/22 — "Divide and Conquer DP optimization", reduces certain O(n²) DP to O(n log n))
- Parallel/distributed D&C algorithms (MapReduce is fundamentally D&C at scale — **huge relevance to your Data Engineering background**, connect this to real distributed systems)

---

## 🌍 Best Resources
- 🎥 **MIT 6.046J — Divide and Conquer lectures** (FFT, Strassen's, Master theorem — taught by Erik Demaine, phenomenal): https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/
- 📘 CLRS Ch.4 (Divide-and-Conquer: Strassen's, Master theorem), Ch.30 (Polynomials and FFT)
- 🎥 [Reducible — "The Fast Fourier Transform" (best visual intuition, YouTube, free)](https://www.youtube.com/watch?v=h7apO7q16V0)
- 📄 [Karatsuba algorithm explained (CP-Algorithms)](https://cp-algorithms.com/algebra/big-integer.html)

## 🧩 Curated Problems
**Medium**
`maximum-subarray` (D&C variant) · `kth-largest-element-in-an-array` (Quickselect) · `count-of-smaller-numbers-after-self` (merge sort)

**Hard**
`median-of-two-sorted-arrays` · `reverse-pairs` · `count-of-range-sum`

**Extra-Hard / Competitive**
- Implement Karatsuba multiplication for big integers
- Implement Strassen's Matrix Multiplication and benchmark against naive O(n³) for large matrices
- Implement FFT for polynomial multiplication (or convolution) from scratch
- Closest Pair of Points (2D geometry, O(n log n))

## ✅ Mastery Checklist
- [ ] Can derive and apply Master Theorem instantly to any D&C recurrence
- [ ] Implemented Karatsuba and Strassen's from scratch
- [ ] Understand FFT well enough to explain why it speeds up convolution/polynomial multiplication
