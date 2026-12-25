# 7. Two Pointer Technique

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST**  
> **Focus on:** Opposite-direction, fast/slow, 3Sum family.  
> **Skip / later:** Two-pointer DP optimisations.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Opposite-direction pointers (start/end converging) — sorted array problems
- Same-direction pointers (slow/fast, read/write) — in-place array modification

### Intermediate
- Fast & Slow pointers (Floyd's Cycle Detection / Tortoise-and-Hare) — cycle detection in linked lists/arrays
- Two pointers on two different arrays/strings (merge, intersection)
- Partitioning pattern (Dutch National Flag extends this)
- Sliding a fixed "window" via two pointers (bridges directly into Topic 8)

### Advanced
- Two pointers + binary search hybrid (3Sum with binary search inner loop)
- Multi-pointer patterns (4Sum, K-Sum generalized via recursion + two pointers)
- Two pointers on linked lists for finding middle, detecting/removing cycle start (Floyd's algorithm proof — know the math: why 2nd meeting point = cycle start)

### Extra-Hard / Competitive
- Two-pointer optimization of O(n²) DP into O(n) (e.g., certain knapsack/partition variants)
- Merge K sorted arrays using pointers + heap hybrid
- Two-pointer approach for "minimum window" problems requiring shrink/expand with complex state (bridges to sliding window extra-hard)

---

## 🌍 Best Resources
- 🎥 **NeetCode — Two Pointers playlist**: https://neetcode.io/practice
- 📘 [Educative — Grokking the Coding Interview: "Two Pointers" pattern](https://www.educative.io/courses/grokking-the-coding-interview) (paid, but this pattern-course is worth it)
- 📘 Striver's Two Pointer + Sliding Window sheet: https://takeuforward.org/plus/dsa/sheets/two-pointers-sliding-window
- 🎥 [Errichto — Two Pointers technique (Competitive Programming)](https://www.youtube.com/watch?v=3RC3Nq0oL2E)

## 🧩 Curated Problems
**Easy**
`two-sum-ii-input-array-is-sorted` · `valid-palindrome` · `reverse-string` · `merge-sorted-array` · `remove-duplicates-from-sorted-array` · `linked-list-cycle`

**Medium**
`3sum` · `3sum-closest` · `container-with-most-water` · `sort-colors` · `remove-nth-node-from-end-of-list` · `linked-list-cycle-ii` · `boats-to-save-people` · `partition-list`

**Hard**
`trapping-rain-water` · `4sum` · `minimum-window-substring` (two-pointer + hashmap hybrid) · `palindrome-partitioning-ii`

**Extra-Hard**
- K-Sum generalized (recursive two pointer for arbitrary K)
- Median of a data stream using two pointers/heaps

## ✅ Mastery Checklist
- [ ] Instantly recognize when a problem reduces from O(n²) brute force to O(n) two-pointer after sorting
- [ ] Can prove Floyd's cycle detection meeting-point math on a whiteboard
- [ ] Solved 3Sum/4Sum family without looking at solutions
