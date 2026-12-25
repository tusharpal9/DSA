# 8. Window Sliding Technique

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST**  
> **Focus on:** Fixed and variable windows, atMost(K) trick, monotonic deque for window max.  
> **Skip / later:** Multi-dimensional windows, monotonic queue DP optimisation.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Fixed-size window (sum/average of every window of size k)
- Variable-size window (expand right, shrink left based on condition)

### Intermediate
- Window with hashmap state (character frequency, distinct count)
- "At most K" trick to solve "exactly K" problems (`exactly(K) = atMost(K) - atMost(K-1)`) — very important trick, asked often
- Monotonic deque for sliding window max/min (O(n) instead of O(nk))

### Advanced
- Sliding window on strings with pattern matching (permutation-in-string, anagram matching)
- Two-window / multi-condition sliding window (e.g., longest substring with at most 2 distinct + additional constraint)
- Sliding window minimum/maximum with tie-breaking, used in monotonic queue DP optimization

### Extra-Hard / Competitive
- Sliding window + Binary Search combos (minimum window satisfying a numeric threshold)
- Sliding Window optimization for DP (Monotonic Queue Optimization — reduces O(nk) DP to O(n), appears in Jump Game VI / constrained subsequence sum)
- Multi-dimensional sliding window (2D submatrix max sum window)

---

## 🌍 Best Resources
- 🎥 **NeetCode — Sliding Window playlist** (all patterns end-to-end): https://neetcode.io/practice
- 📘 Educative — Grokking the Coding Interview: "Sliding Window" pattern (paid, this is THE reference for this topic)
- 📄 [LeetCode Explore Card: Sliding Window](https://leetcode.com/explore/learn/card/queue-stack/)
- 🎥 [Monotonic Queue / Deque optimization explained — Errichto](https://www.youtube.com/watch?v=DfljaUwZsOk)

## 🧩 Curated Problems
**Easy**
`maximum-average-subarray-i` · `contains-duplicate-ii`

**Medium**
`longest-substring-without-repeating-characters` · `longest-repeating-character-replacement` · `permutation-in-string` · `find-all-anagrams-in-a-string` · `fruit-into-baskets` · `max-consecutive-ones-iii` · `subarray-product-less-than-k` · `minimum-size-subarray-sum` · `k-radius-subarray-averages`

**Hard**
`minimum-window-substring` · `sliding-window-maximum` · `longest-substring-with-at-most-k-distinct-characters` (paid on LC, well-known problem)

**Extra-Hard**
- `constrained-subsequence-sum` (DP + monotonic deque optimization)
- `jump-game-vi` (DP + sliding window max)
- Sliding window median (two heaps + window, hard variant)

## ✅ Mastery Checklist
- [ ] Can convert brute-force O(n²)/O(nk) string/array window problems to O(n) instantly
- [ ] Comfortable with monotonic deque for O(n) window max/min
- [ ] Know the "exactly K = atMost(K) - atMost(K-1)" trick and can apply it live
