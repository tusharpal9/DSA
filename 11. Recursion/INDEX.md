# 11. Recursion & Backtracking Foundations

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST**  
> **Focus on:** Choose-explore-unchoose template, subsets/permutations/combination sum, memoisation.  
> **Skip / later:** Bitmask backtracking, branch and bound.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Base case + recursive case; recursion tree visualization
- Stack frame understanding — why deep recursion causes `RecursionError` in Python (default limit ~1000), `sys.setrecursionlimit`
- Simple recursion: factorial, power, sum of digits, Fibonacci (and why naive Fibonacci is O(2^n))
- Tail recursion (concept — note Python does NOT optimize tail calls, unlike Scheme/Haskell)

### Intermediate
- Recursion on arrays/strings (reverse, palindrome check recursively)
- Recursion → Memoization transition (top-down DP preview, bridges to Topic 21)
- Multiple recursive calls & branching (subsets, permutations, combinations)
- Recursion + backtracking template: **choose → explore → un-choose**

### Advanced
- Full Backtracking pattern mastery:
  - Subsets / Subsets with duplicates
  - Permutations / Permutations with duplicates
  - Combination Sum family
  - N-Queens, Sudoku Solver (constraint satisfaction)
  - Word Search / Word Break (grid + string backtracking)
- Pruning techniques to cut exponential search space early
- Recursion with multiple return values / passing mutable accumulators correctly (Python gotcha: mutable default args)

### Extra-Hard / Competitive
- Recursion converted to explicit stack-based iteration (avoid stack overflow for very deep trees)
- Backtracking with bitmasking (subsets represented as bitmask for O(1) state checks — bridges to Bitwise topic)
- Branch and Bound as pruning-enhanced backtracking (bridges to Topic 23.4)
- Recursion in divide-and-conquer proofs (Master theorem application, bridges to Topic 2 & 23.3)

---

## 🌍 Best Resources
- 🎥 **NeetCode — Backtracking playlist**: https://neetcode.io/practice
- 📘 Striver's Recursion + Backtracking sheet: https://takeuforward.org/strivers-a2z-dsa-course/strivers-a2z-dsa-course-sheet-2
- 🎥 [Abdul Bari — Recursion & Backtracking N-Queens/Sudoku](https://www.youtube.com/watch?v=xFAyeAin9Rk)
- 📘 *Elements of Programming Interviews* Ch.15 (Recursion)
- Paid: Educative "Grokking the Coding Interview: Patterns for Backtracking"

## 🧩 Curated Problems
**Easy**
`climbing-stairs` · `power-of-x` (`pow(x,n)`) · `fibonacci-number` · `reverse-linked-list` (recursive)

**Medium**
`subsets` · `subsets-ii` · `permutations` · `permutations-ii` · `combinations` · `combination-sum` · `combination-sum-ii` · `generate-parentheses` · `letter-combinations-of-a-phone-number` · `palindrome-partitioning` · `word-search`

**Hard**
`n-queens` · `n-queens-ii` · `sudoku-solver` · `word-search-ii` (backtracking + Trie) · `restore-ip-addresses`

**Extra-Hard / Competitive**
- Rat in a Maze (all paths) with pruning (GfG classic)
- M-Coloring problem (graph backtracking)
- Word Break II (return all valid sentence constructions, not just boolean)
- Expression Add Operators (`***` — insert +,-,* to reach target)

## ✅ Mastery Checklist
- [ ] Can write the "choose-explore-unchoose" backtracking template from memory
- [ ] Solved N-Queens and Sudoku Solver without hints
- [ ] Comfortable converting brute-force recursion → memoized recursion (sets up Topic 21 DP)
