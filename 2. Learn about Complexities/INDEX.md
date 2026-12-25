# 2. Time & Space Complexity — Big-O Analysis

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST**  
> **Focus on:** Big-O of loops/recursion, Master Theorem (basic use), amortized O(1) append, space complexity of recursion.  
> **Skip / later:** Potential/accounting method proofs, Akra-Bazzi, cache-oblivious algorithms, deep P vs NP theory (just know the definitions).

> **Goal:** Every answer you give in an interview must come with complexity analysis, unprompted. This is non-negotiable at top companies (Google, Microsoft, Amazon, Atlassian, top AI product companies). Weak Big-O intuition is the #1 reason experienced candidates fail rounds despite correct code.

## 📚 Concepts (Basic → Advanced → Extra)

### Basic
- What is Big-O, Big-Θ (Theta), Big-Ω (Omega) — the difference (worst/tight/best bound)
- Constant, Logarithmic, Linear, Linearithmic (n log n), Quadratic, Cubic, Exponential, Factorial complexity
- Analyzing loops: single, nested, sequential loops
- Space complexity: auxiliary space vs input space; recursion stack space

### Intermediate
- Amortized analysis (e.g., dynamic array resizing, `ArrayList`/Python `list.append`)
- Recurrence relations & how to solve them:
  - Substitution method
  - Recursion tree method
  - **Master Theorem** (must-know cold — asked directly in interviews)
- Complexity of recursive algorithms (e.g., Fibonacci naive O(2^n) vs memoized O(n))
- Best/Average/Worst case analysis (e.g., QuickSort O(n log n) avg vs O(n²) worst)

### Advanced / Extra-Hard
- Amortized analysis via **Potential Method** / **Aggregate Method** / **Accounting Method** (CLRS Ch.17)
- Complexity classes: P, NP, NP-Complete, NP-Hard (know definitions + classic NP-Complete problems: SAT, TSP, Knapsack, Vertex Cover, Graph Coloring) — asked in top-tier / research-oriented interviews
- Space-Time tradeoffs (hashing vs sorting, precomputation)
- Analyzing complexity of divide-and-conquer via Master Theorem cases (case 1/2/3), and Akra-Bazzi method for uneven splits
- Cache complexity / cache-oblivious algorithms (very advanced, relevant for systems-heavy roles)

---

## 🌍 Best Resources
- 🎥 **Abdul Bari — Asymptotic Analysis** (YouTube) — best visual intuition for beginners: search "Abdul Bari Asymptotic Notations"
- 📘 **CLRS (Introduction to Algorithms)** — Chapter 3 (Growth of Functions) & Chapter 4 (Divide-and-Conquer, Master Theorem) — the definitive reference
- 🎥 **MIT 6.006 Introduction to Algorithms** (free, OCW) — https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/
- 📄 [Big-O Cheat Sheet](https://www.bigocheatsheet.com/) — quick reference for all common DS/algo complexities
- 🎥 [NeetCode — Big O Notation](https://neetcode.io/) explainer video
- Paid: **Educative — "Data Structures for Coding Interviews"** has a strong complexity primer module

---

## 🧩 Practice (complexity-focused, not just coding)
- Manually derive complexity for every solution in `3. Array/` through `23. Other Algorithms/` — write it as a comment above each solution.
- Solve recurrence relations by hand: T(n) = 2T(n/2) + n, T(n) = T(n-1) + n, T(n) = T(n/2) + 1, T(n) = 3T(n/3) + n
- GfG practice: [Analysis of Algorithms Quiz](https://www.geeksforgeeks.org/quiz-corner-gq/) filter by "Complexity"

## ✅ Mastery Checklist
- [ ] Can state Master Theorem all 3 cases from memory and apply instantly
- [ ] Can derive amortized O(1) for dynamic array append
- [ ] Know NP-Complete vs NP-Hard vs P distinction and can name 5 NP-Complete problems
- [ ] Never write code in this repo without a complexity comment
