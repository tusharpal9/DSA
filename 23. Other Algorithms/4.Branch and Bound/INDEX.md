# 23.4 Branch and Bound

> **⭐ Priority for my target (senior AI engineer roles): ⚪ OPTIONAL / skip**  
> **Focus on:** Not asked in AI engineer interviews.  
> **Skip / later:** Whole folder.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Branch and Bound (B&B) vs plain Backtracking: B&B uses a **bounding function** to estimate best-possible outcome from a partial solution and prunes branches that can't beat the current best
- Building blocks: state-space tree, bounding function, best-first vs depth-first exploration

### Intermediate
- 0/1 Knapsack via Branch and Bound (bound using fractional knapsack upper estimate)
- Job Assignment Problem (B&B with cost matrix reduction — Hungarian-algorithm-adjacent)
- Traveling Salesman Problem via B&B (reduced cost matrix bounding, much faster than brute force for many practical inputs)

### Advanced
- Best-First Branch and Bound using a priority queue (explore most promising node first, not just DFS order)
- N-Queens via Branch and Bound (bounding via partial conflict count) — compare speed vs pure backtracking
- 8-puzzle / 15-puzzle solving via B&B with heuristic bounds (Manhattan distance) — this is literally A* search, a great bridge to AI search algorithms

### Extra-Hard / Competitive
- Integer Linear Programming (ILP) solvers use Branch and Bound at their core — relevant if you ever touch OR-Tools/CPLEX/Gurobi in ML optimization work
- Branch and Cut (B&B + cutting planes) — used in real-world combinatorial optimization solvers
- Parallel Branch and Bound (distributing the search tree across workers) — connects again to distributed systems background

---

## 🌍 Best Resources
- 📄 [GfG — Branch and Bound series](https://www.geeksforgeeks.org/branch-and-bound-algorithm/)
- 🎥 [Abdul Bari — Branch and Bound (0/1 Knapsack, TSP, Job Assignment)](https://www.youtube.com/watch?v=yHPnQvGaEqE)
- 📘 *Introduction to Algorithms: A Creative Approach* — Udi Manber (has excellent B&B treatment)
- 📄 [OR-Tools documentation](https://developers.google.com/optimization) — see how B&B is used in real production solvers (Google's own library — great practical context for AI Engineer roles)

## 🧩 Curated Problems
- 0/1 Knapsack via Branch and Bound (implement + compare runtime vs DP solution)
- Job Assignment Problem (minimize total cost, B&B with cost matrix reduction)
- N-Queens via Branch and Bound vs pure backtracking — benchmark node count explored
- 8-Puzzle solver using B&B/A* with Manhattan distance heuristic
- Traveling Salesman Problem (small n) via B&B — compare vs bitmask DP (Topic 19/21) for the same n

## ✅ Mastery Checklist
- [ ] Can explain the difference between Backtracking and Branch and Bound clearly with an example
- [ ] Implemented 0/1 Knapsack and TSP using Branch and Bound
- [ ] Understand how B&B underlies real-world ILP solvers (OR-Tools/CPLEX)
