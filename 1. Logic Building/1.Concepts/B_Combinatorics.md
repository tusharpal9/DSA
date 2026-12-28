# B. Combinatorics — Notes in Simple English

> **What this chapter is about:** smart counting. "How many ways…?" questions, and the recurrence relations that describe recursive algorithms. This is the maths behind backtracking, DP and complexity analysis.

[⬅ Back to index](1.md)

---

## 1. Basic counting rules (Sum rule and Product rule)

**What it is (simple):**
- **Sum rule (OR):** if you can do task A in `m` ways **or** task B in `n` ways (not both), total = `m + n`.
- **Product rule (AND):** if you do step A in `m` ways **and then** step B in `n` ways, total = `m × n`.

**Example:**
- Lunch: 3 pizzas **or** 4 burgers → 3 + 4 = 7 choices.
- Outfit: 3 shirts **and** 4 trousers → 3 × 4 = 12 outfits.
- A 4-digit PIN: 10 × 10 × 10 × 10 = 10,000.
- Number of subsets of n items: each item is "in" or "out" → 2 × 2 × … = **2ⁿ**. This is why "generate all subsets" is O(2ⁿ).

**Why it matters:** estimating brute-force size quickly ("is 2ⁿ okay for n = 20? yes, ~1 million; for n = 50? no").

**Remember it:** *"OR → add. AND → multiply."*

**Read more:**
- 📄 [Rule of product (Wikipedia)](https://en.wikipedia.org/wiki/Rule_of_product) · [Rule of sum](https://en.wikipedia.org/wiki/Rule_of_sum)
- 🎥 [Khan Academy — Counting, permutations and combinations](https://www.khanacademy.org/math/statistics-probability/counting-permutations-and-combinations)
- 📘 MIT MCS book, "Counting" chapters — [free PDF](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf)

---

## 2. Tree diagram

**What it is (simple):** draw every choice as a branch. Each path from root to leaf is one outcome. Count the leaves = count the outcomes.

**Example (toss a coin twice):**
```
          start
        /       \
       H         T
      / \       / \
     H   T     H   T     → 4 outcomes: HH, HT, TH, TT
```

**Why it matters:** this is exactly the **recursion tree** of a backtracking solution. When you write `subsets()` or `permutations()`, draw the tree first — the number of leaves tells you the complexity, and it shows where to prune.

**Remember it:** *"Every recursive call is a branch. Count the leaves."*

**Read more:**
- 🎥 [Khan Academy — Probability (tree diagrams are used throughout)](https://www.khanacademy.org/math/statistics-probability/probability-library)
- 🎥 NeetCode backtracking videos (search "NeetCode subsets") — he draws the decision tree for every problem

---

## 3. Permutations and Combinations

**What it is (simple):**
- **Permutation = order matters** (arrangements). Choosing r out of n in order: `nPr = n! / (n−r)!`
- **Combination = order doesn't matter** (selections). Choosing r out of n: `nCr = n! / (r! × (n−r)!)`

**Example:** 5 friends, 3 chairs.
- Seat 3 people in a row (order matters): 5P3 = 5 × 4 × 3 = **60**
- Pick a team of 3 (order doesn't matter): 5C3 = 60 / 3! = **10**

```python
import math, itertools
print(math.perm(5, 3), math.comb(5, 3))       # 60 10
print(list(itertools.combinations("ABC", 2)))  # [('A','B'), ('A','C'), ('B','C')]
print(len(list(itertools.permutations("ABC"))))# 6
```

**Useful facts:**
- Pascal's rule: `C(n, r) = C(n−1, r−1) + C(n−1, r)` → Pascal's triangle, and a DP way to compute nCr.
- Grid paths: moving only right/down in an m×n grid = `C(m+n−2, m−1)`.

**Why it matters:** "Unique Paths", "Pascal's Triangle", generating permutations/combinations in backtracking, counting pairs (`n·(n−1)/2` pairs = C(n,2)).

**Remember it:** *"Permutation = Position matters. Combination = Club (just members)."*

**Read more:**
- 📄 [Permutation (Wikipedia)](https://en.wikipedia.org/wiki/Permutation) · [Combination (Wikipedia)](https://en.wikipedia.org/wiki/Combination)
- 📄 [CP-Algorithms — Binomial coefficients](https://cp-algorithms.com/combinatorics/binomial-coefficients.html)
- 📄 [Python `itertools` docs](https://docs.python.org/3/library/itertools.html)
- 💻 Practice: [Unique Paths](https://leetcode.com/problems/unique-paths/) -solve· [Pascal's Triangle](https://leetcode.com/problems/pascals-triangle/) · [Permutations](https://leetcode.com/problems/permutations/) · [Combinations](https://leetcode.com/problems/combinations/) · [Permutation Sequence](https://leetcode.com/problems/permutation-sequence/)

---

## 4. Pigeonhole principle

**What it is (simple):** if you put **more than n items into n boxes**, at least one box gets **2 or more** items. Obvious, but surprisingly powerful.

**Example:**
- 13 people → at least two share a birth month.
- An array of n+1 numbers, each between 1 and n → **some number must repeat**. (This is the key idea in "Find the Duplicate Number".)

**Why it matters:** proving that a duplicate/collision must exist. **Hash collisions are unavoidable** for this reason — infinite possible keys, finite buckets.

**Remember it:** *"More pigeons than holes → someone shares."*

**Read more:**
- 📄 [Pigeonhole principle (Wikipedia)](https://en.wikipedia.org/wiki/Pigeonhole_principle)
- 💻 Practice: [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) Solve- Leetcode/DSA/DSA/6. Hashing/find-the-duplicate-number.py
· [First Missing Positive](https://leetcode.com/problems/first-missing-positive/) · [Maximum Gap](https://leetcode.com/problems/maximum-gap/) (bucket + pigeonhole idea)

---

## 5. Inclusion-Exclusion principle

**What it is (simple):** when counting things in groups that **overlap**, add the groups, then **subtract the overlap** you counted twice.

`Two sets: |A ∪ B| = |A| + |B| − |A ∩ B|`

`Three sets: |A ∪ B ∪ C| = |A| + |B| + |C| − |A ∩ B| - |A ∩ C| - |B ∩ C| + |A ∩ B ∩ C|`


For three sets: add singles, subtract pairs, add back the triple.

**Example 1:** In a class, 20 like cricket, 15 like football, 5 like both. How many like at least one? `20 + 15 − 5 = 30`.

Numbers 1-100 divisible by 2 or 3: `50 + 33 − 16 = 67` (16 numbers are divisible by 6).

Let A be the set of integers from 1 to 100 that are multiples of 2, then ∣A∣=50.
Let B be the set of integers from 1 to 100 that are multiples of 3, then ∣B∣=33. 
Now, A ∩ B is the set of integers from 1 to 100 that are multiples of both 2 and 3, and hence are multiples of 6, implying 
∣A∩B∣=16.
|A ∪ B| = |A| + |B| − |A ∩ B|
50 + 33 − 16 = 67

**Example 2:**A local grocery store in the outback newly opened. They were offering 1 free bottle Marmite to every 11 th
customer and 1 free pound of kangaroo meat for every 13 th
customer. If there were 1000 customers that visited them on opening day, how many customers walked away with free goodies?


• Customers getting Marmite |A| Divide 1000 by 11 and round down: |1000/11| = 90 customers.
• Customers getting kangaroo meat |B|. Divide 1000 by 13 and round down: |1000/13|= 76 customers.
• Customers getting both |A ∩ B| Since 11 and 13 share no common factors, their least common multiple is 11 x 13 = 143. Divide 1000 by 143 and round down: (1000 / 143 = 6) customers.
• Final calculation. (90 + 76 - 6 = 160) unique customers.
```python
n = 100
print(n//2 + n//3 - n//6)   # 67
```

**Why it matters:** counting problems ("how many numbers ≤ N divisible by a, b or c"), and it's the same idea as SQL `UNION` vs `UNION ALL`, or computing recall/precision overlaps.

**Remember it:** *"Add the circles, subtract the overlaps."* (Think of a Venn diagram.)

**Read more:**
- 📄 [Inclusion–exclusion principle (Wikipedia)](https://en.wikipedia.org/wiki/Inclusion%E2%80%93exclusion_principle)
- 📄 [CP-Algorithms — Inclusion-exclusion](https://cp-algorithms.com/combinatorics/inclusion-exclusion.html)
- 💻 Practice: [Ugly Number III](https://leetcode.com/problems/ugly-number-iii/) Half solve- Leetcode/DSA/DSA/4. Searching Algorithms/ugly-number-iii.py
 [Nth Magical Number](https://leetcode.com/problems/nth-magical-number/)

---

## 6. Recurrence relations

**What it is (simple):** an equation that defines a value **using earlier values of itself**. Every recursive function has one.

**Examples:**
- Fibonacci: `F(n) = F(n−1) + F(n−2)`, with `F(0)=0, F(1)=1`
- Climbing stairs (1 or 2 steps): `ways(n) = ways(n−1) + ways(n−2)` — same as Fibonacci!
- Merge sort time: `T(n) = 2T(n/2) + n` → solves to **O(n log n)**
- Binary search time: `T(n) = T(n/2) + 1` → **O(log n)**

**How to solve time recurrences:**
1. **Recursion tree:** draw levels, add work per level.
2. **Master Theorem** for `T(n) = aT(n/b) + f(n)`: compare `f(n)` with `n^(log_b a)`.
   - f smaller → `O(n^(log_b a))` · equal → `O(n^(log_b a) · log n)` · f bigger → `O(f(n))`

**Why it matters:** **DP is literally "write the recurrence, then store answers"**. Being able to write the recurrence is the hardest and most important DP skill.

**Remember it:** *"Define the answer for n using answers for smaller n. Then memoise."*

**Read more:**
- 📄 [Recurrence relation (Wikipedia)](https://en.wikipedia.org/wiki/Recurrence_relation)
- 📄 [Master theorem (Wikipedia)](https://en.wikipedia.org/wiki/Master_theorem_(analysis_of_algorithms))
- 🎥 Abdul Bari — "Recurrence Relations" and "Master Theorem" videos (YouTube)

2.1.1 Recurrence Relation (T(n)= T(n-1) + 1) #1-https://www.youtube.com/watch?v=4V30R3I1vLI&list=PLDN4rrl48XKpZkf03iYFl-O29szjTrs_O&index=19,
2.1.2 Recurrence Relation (T(n)= T(n-1) + n) #2-https://www.youtube.com/watch?v=IawM82BQ4II&list=PLDN4rrl48XKpZkf03iYFl-O29szjTrs_O&index=20
2.1.3 Recurrence Relation (T(n)= T(n-1) + log n) #3-https://www.youtube.com/watch?v=MhT7XmxhaCE&list=PLDN4rrl48XKpZkf03iYFl-O29szjTrs_O&index=
2.1.4 Recurrence Relation T(n)=2 T(n-1)+1 #4-https://www.youtube.com/watch?v=JvcqtZk2mng&list=PLDN4rrl48XKpZkf03iYFl-O29szjTrs_O&index=
2.2 Masters Theorem Decreasing Function-https://www.youtube.com/watch?v=CyknhZbfMqc&list=PLDN4rrl48XKpZkf03iYFl-O29szjTrs_O&index=23

- 📘 CLRS *Introduction to Algorithms*, chapter 4
- 💻 Practice: [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) solve · [Fibonacci Number](https://leetcode.com/problems/fibonacci-number/) · [N-th Tribonacci Number](https://leetcode.com/problems/n-th-tribonacci-number/)

---

## 7. Algorithms and Complexity (counting the work)

**What it is (simple):** using counting to measure **how the running time grows** as input grows. Big-O keeps only the fastest-growing term and drops constants.

| Big-O | Name | Example | n = 1,000,000 → roughly |
|---|---|---|---|
| O(1) | constant | dict lookup | 1 step |
| O(log n) | logarithmic | binary search | 20 steps |
| O(n) | linear | one loop | 1 million |
| O(n log n) | linearithmic | sorting | 20 million |
| O(n²) | quadratic | two nested loops | 10¹² ❌ too slow |
| O(2ⁿ) | exponential | all subsets | impossible beyond n≈25 |

**Rule of thumb:** a judge does about **10⁸ simple operations per second** (Python more like 10⁷). Use the input size to guess the required complexity: n ≤ 20 → 2ⁿ okay · n ≤ 10⁴ → n² okay · n ≤ 10⁶ → need n log n or n.

**Remember it:** *"Look at n, pick the complexity, then pick the algorithm."*

**Read more:**
- 📄 [Big O notation (Wikipedia)](https://en.wikipedia.org/wiki/Big_O_notation) · [Big-O Cheat Sheet](https://www.bigocheatsheet.com/)
- 🎥 [MIT 6.006 Introduction to Algorithms (free)](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)
- See also folder [`2. Learn about Complexities`](../../2.%20Learn%20about%20Complexities/INDEX.md)

---

## 📚 Whole-chapter resources
| Type | Resource | Why |
|---|---|---|
| 🎥 Free | [Khan Academy — Counting & combinatorics](https://www.khanacademy.org/math/statistics-probability/counting-permutations-and-combinations) | Easiest start |
| 📘 Free | [MIT MCS book — Counting part](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) | Deep and clear |
| 📘 Book | *Discrete Mathematics and Its Applications* — Kenneth Rosen | Huge set of worked examples |
| 📄 Free | [CP-Algorithms — Combinatorics](https://cp-algorithms.com/) | Code-first |
| 💻 Practice | [LeetCode Combinatorics tag](https://leetcode.com/tag/combinatorics/) | Interview-style |

## ✅ Self-check
1. How many 3-letter codes can you make from A-Z if letters can repeat? If they can't?
2. Team of 4 from 10 people: permutation or combination? Compute it.
3. Explain with the pigeonhole principle why "Find the Duplicate Number" always has a duplicate.
4. Write the recurrence for "number of ways to climb n stairs with 1, 2 or 3 steps".
5. Solve `T(n) = 2T(n/2) + n` using a recursion tree.
