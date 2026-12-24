# 23.2 Backtracking Algorithm (Deep Dive)

> **⭐ Priority for my target (senior AI engineer roles): 🟡 SHOULD**  
> **Focus on:** Already covered in `11. Recursion`; use this folder only for extra practice.  
> **Skip / later:** Heavy constraint-solver problems.

> Overlaps with Topic 11 (Recursion). This subfolder is for treating Backtracking as its **own paradigm** — constraint satisfaction, exhaustive search with pruning — separate from basic recursion warm-ups.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Backtracking template: `choose → explore(recurse) → un-choose (backtrack)`
- Decision tree visualization — understand exponential branching and where pruning cuts it

### Intermediate
- Constraint Satisfaction Problems (CSP): N-Queens, Sudoku Solver, Graph Coloring
- Combinatorial generation: permutations, combinations, subsets (with/without duplicates)
- Path-finding backtracking: Rat in a Maze, Word Search, all paths in a grid

### Advanced
- Pruning strategies: forward checking, constraint propagation (reduce branching before recursing)
- Backtracking + memoization hybrid (when subproblems repeat — transitions into DP)
- Backtracking with bitmask state representation (faster state checks, O(1) instead of O(n) array scan)

### Extra-Hard / Competitive
- Exact Cover problem — **Knuth's Algorithm X with Dance Links (DLX)** — used to solve Sudoku/N-Queens/Pentomino puzzles optimally; a strong depth signal for algorithm-heavy interviews
- Branch and Bound as backtracking + best-first pruning (see subfolder 4)
- Backtracking for SAT solvers (basic DPLL algorithm concept) — relevant if targeting research/theory-heavy roles

---

## 🌍 Best Resources
- 🎥 **NeetCode — Backtracking playlist**
- 🎥 [Abdul Bari — N-Queens & Backtracking fundamentals]
- 📄 [Knuth's Algorithm X / Dance Links explained](https://www.ocf.berkeley.edu/~jchu/publicportal/sudoku/0011047.pdf) (Knuth's original paper — advanced read)
- Paid: Educative "Grokking the Coding Interview: Backtracking patterns"

## 🧩 Curated Problems
Same problem set as Topic 11 advanced tier — practice these again focusing purely on **pruning efficiency**:
`n-queens` · `sudoku-solver` · `word-search-ii` · `combination-sum` · `palindrome-partitioning` · `restore-ip-addresses` · `matchsticks-to-square` · `partition-to-k-equal-sum-subsets`

**Extra-Hard**
- Implement Algorithm X with Dance Links to solve Sudoku or N-Queens in near-optimal time
- M-Coloring Problem — count/find all valid colorings of a graph with M colors

## ✅ Mastery Checklist
- [ ] Can add at least 2 pruning optimizations to a naive backtracking solution and explain the speedup
- [ ] Understand Algorithm X / DLX at a conceptual level
