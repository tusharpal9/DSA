# 23. Other Algorithms — Overview

> **⭐ Priority for my target (senior AI engineer roles): ⚪ OPTIONAL (except bitwise basics and randomised algorithms)**  
> **Focus on:** Bitwise basics (2-3 days) and reservoir sampling / MinHash / LSH (relevant to vector search).  
> **Skip / later:** Branch and bound, geometric algorithms, FFT/Strassen implementation.

This folder groups specialized algorithmic paradigms that don't fit neatly into a single data structure. Each subfolder has its own detailed `INDEX.md`. Read this file first for the big picture, then dive into subfolders.

## 📂 Subfolders
| Folder | Topic | Priority for you |
|---|---|---|
| `1.Bitwise Algorithms/` | Bit manipulation | High — fast, frequently asked, small footprint to master |
| `2.Backtracking Algorithm/` | Exhaustive search with pruning | High — overlaps with Topic 11, revisit as pure pattern |
| `3.Divide and conquer/` | Split-solve-combine paradigm | High — foundational (sorting, Master theorem) |
| `4.Branch and Bound/` | Optimized backtracking with bounds | Medium — optimization-heavy roles, less common in pure SDE interviews |
| `5.Geometric algorithms/` | Computational geometry | Medium — asked at companies with mapping/graphics/robotics needs |
| `5.Randomized algorithms/` | Algorithms using randomness | High — very relevant given your Data Science/ML background |

## 🌍 General Resources for this whole category
- 📘 CLRS — covers Divide & Conquer (Ch.4), Randomized Algorithms scattered throughout (Ch.5, quicksort, hashing)
- 📘 *Computational Geometry: Algorithms and Applications* — de Berg et al. (the standard textbook for geometry algorithms)
- 🎥 [MIT 6.046J Design and Analysis of Algorithms](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/) — covers randomized algorithms, branch & bound context, advanced D&C
- 📘 [CP-Algorithms.com](https://cp-algorithms.com/) — has dedicated sections for geometry, bitwise tricks, and combinatorics

## ✅ Folder-level Checklist
- [ ] Completed all 6 subfolder checklists
- [ ] Can identify, within a minute of reading a new problem, which of these 6 paradigms (if any) applies
