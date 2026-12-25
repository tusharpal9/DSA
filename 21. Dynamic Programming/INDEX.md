# 21. Dynamic Programming (DP)

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST (patterns 1-7 + 10)**  
> **Focus on:** 1D DP, knapsack, LCS/edit distance, LIS, palindrome DP, grid DP, stocks, tree DP. Patterns 8 (intervals) = SHOULD.  
> **Skip / later:** Patterns 9, 11, 12, 13 and every Extra-Hard optimisation (Knuth, CHT, SOS, profile DP).

> This is the single highest-leverage topic for top-tier interviews (Google, Meta, Amazon, Microsoft). Budget the most DSA time here, but focus on the common patterns (1-7, 10), not competitive-programming optimisations.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Overlapping subproblems + optimal substructure — the 2 conditions that make DP applicable
- Memoization (top-down, recursion + cache) vs Tabulation (bottom-up, iterative table)
- 1D DP: Fibonacci, Climbing Stairs, House Robber
- State definition — the most important skill: "what does `dp[i]` represent?"

### Intermediate — DP Patterns (learn as *patterns*, not isolated problems)
1. **0/1 Knapsack pattern**: Subset Sum, Partition Equal Subset Sum, Target Sum, Coin Change (min coins), Coin Change II (combinations)
2. **Unbounded Knapsack pattern**: Rod Cutting, Coin Change, Combination Sum IV
3. **Longest Common Subsequence (LCS) family**: LCS, Longest Common Substring, Shortest Common Supersequence, Edit Distance, Distinct Subsequences
4. **Longest Increasing Subsequence (LIS) family**: LIS (O(n²) and O(n log n) with binary search), Russian Doll Envelopes, Maximum Envelope Stack
5. **Palindrome DP**: Longest Palindromic Subsequence, Palindromic Substrings, Minimum insertions/deletions to make palindrome
6. **Matrix/Grid DP**: Unique Paths, Minimum Path Sum, Dungeon Game, Cherry Pickup
7. **DP on Stocks**: Best Time to Buy/Sell Stock I–IV, with cooldown, with transaction fee

### Advanced
8. **DP on Intervals**: Burst Balloons, Matrix Chain Multiplication, Palindrome Partitioning II, Minimum Cost to Merge Stones
9. **DP with Bitmasking**: Traveling Salesman Problem, Assign Tasks to Workers, Partition to K Equal Sum Subsets
10. **DP on Trees**: Diameter of Tree, House Robber III, Max Path Sum in Tree
11. **Digit DP**: Count numbers with a given property in a range [L, R]
12. **DP + Monotonic Deque/Stack optimization**: Jump Game VI, Constrained Subsequence Sum, Sliding Window DP
13. **Probability/Expected Value DP**: Knight Probability in Chessboard, Soup Servings — **directly relevant to your Data Science background**

### Extra-Hard / Competitive
- **Convex Hull Trick / Divide & Conquer DP optimization** (optimize O(n²) DP to O(n log n)) — advanced CP technique
- **Knuth's Optimization** for interval DP (reduces O(n³) to O(n²) under specific conditions)
- Profile DP (broken profile / plug DP) for tiling problems
- SOS DP (Sum over Subsets) — bitmask DP technique for subset-sum-style aggregation, used in competitive programming and some ML feature engineering contexts
- Matrix Exponentiation to compute linear-recurrence DP in O(log n) (e.g., Fibonacci, tiling counts)

---

## 🌍 Best Resources
- 🎥 **NeetCode — DP playlist (all patterns)**: https://neetcode.io/practice
- 📘 **Aditya Verma's DP Playlist (YouTube, free)** — legendary for pattern-based DP teaching (Knapsack variations, LCS, LIS, etc.), search "Aditya Verma Dynamic Programming"
- 📘 Striver's DP series (79 problems, pattern-grouped): https://takeuforward.org/dynamic-programming/striver-dynamic-programming-dp-series/
- 📘 Paid: **Educative — "Grokking Dynamic Programming Patterns for Coding Interviews"** — extremely good pattern classification, worth the money
- 📘 CLRS Ch.15 (Dynamic Programming) — rod cutting, matrix chain, LCS formal treatment
- 📘 *Competitive Programmer's Handbook* (free PDF) Ch.7 — DP with bitmasks, more advanced treatment
- 🎥 [Errichto — DP optimization techniques (Knuth's, CHT, SOS DP)](https://www.youtube.com/watch?v=v2GYS_DdEsY)

## 🧩 Curated Problems (by pattern)

**Foundational (Easy)**
`climbing-stairs` · `house-robber` · `house-robber-ii` · `min-cost-climbing-stairs` · `n-th-tribonacci-number`

**Knapsack Family (Medium)**
`partition-equal-subset-sum` · `target-sum` · `coin-change` · `coin-change-ii` · `combination-sum-iv`

**LCS/Edit Distance Family (Medium-Hard)**
`longest-common-subsequence` · `edit-distance` · `distinct-subsequences` · `shortest-common-supersequence` · `interleaving-string`

**LIS Family (Medium-Hard)**
`longest-increasing-subsequence` · `russian-doll-envelopes` · `maximum-length-of-pair-chain`

**Palindrome DP (Medium-Hard)**
`longest-palindromic-substring` · `longest-palindromic-subsequence` · `palindrome-partitioning-ii` · `minimum-insertion-steps-to-make-a-string-palindrome`

**Grid/Matrix DP (Medium)**
`unique-paths` · `unique-paths-ii` · `minimum-path-sum` · `dungeon-game` · `cherry-pickup`

**Stock DP (Medium)**
`best-time-to-buy-and-sell-stock-iii` · `best-time-to-buy-and-sell-stock-iv` · `best-time-to-buy-and-sell-stock-with-cooldown` · `best-time-to-buy-and-sell-stock-with-transaction-fee`

**Hard**
`regular-expression-matching` · `wildcard-matching` · `burst-balloons` · `word-break-ii` · `scramble-string` · `maximal-rectangle`

**Extra-Hard / Competitive**
- `partition-to-k-equal-sum-subsets` (bitmask DP)
- Traveling Salesman via bitmask DP (n ≤ 20)
- `count-of-smaller-numbers-after-self` combined with DP thinking
- Digit DP: Count numbers ≤ N with digit sum divisible by K (GfG/Codeforces style)
- Matrix Chain Multiplication + print optimal parenthesization

## ✅ Mastery Checklist
- [ ] Can classify any new DP problem into one of the ~13 patterns above within 1-2 minutes
- [ ] Solved 60+ DP problems spanning all patterns
- [ ] Comfortable converting recursion → memoization → tabulation → space-optimized tabulation for every problem
- [ ] Implemented at least one DP optimization technique (monotonic deque, Knuth's, or bitmask DP) beyond textbook basics
