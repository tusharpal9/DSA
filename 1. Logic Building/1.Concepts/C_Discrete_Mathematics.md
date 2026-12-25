# C. Discrete Mathematics — Notes in Simple English

> **What this chapter is about:** the language of logic — sets, true/false statements, functions, relations, proofs by induction, and Boolean algebra. Every `if` condition, SQL query, hash map and correctness proof uses these ideas.

[⬅ Back to index](1.md)

---

## 1. Set theory

**What it is (simple):** a **set** is a collection of **unique** items, order doesn't matter. `{1, 2, 3}` = `{3, 2, 1}`.

| Operation | Symbol | Meaning | Python |
|---|---|---|---|
| Union | A ∪ B | in A **or** B | `A \| B` |
| Intersection | A ∩ B | in A **and** B | `A & B` |
| Difference | A − B | in A but **not** B | `A - B` |
| Symmetric difference | A Δ B | in exactly one | `A ^ B` |
| Subset | A ⊆ B | every A item is in B | `A <= B` |
| Power set | P(A) | all subsets of A (2ⁿ of them) | `itertools` |

**Example:**
```python
A, B = {1, 2, 3}, {2, 3, 4}
print(A | B, A & B, A - B, A ^ B)   # {1,2,3,4} {2,3} {1} {1,4}
```

**Why it matters:** Python `set` gives O(1) membership checks (the "contains duplicate" trick). SQL `UNION`, `INTERSECT`, `EXCEPT`, and `JOIN` are set operations. In ML, **Jaccard similarity** = |A ∩ B| / |A ∪ B| (used in dedup, MinHash, evaluation).

**Remember it:** *"Set = bag of unique things. ∪ = or, ∩ = and."*

**Read more:**
- 📄 [Set (mathematics) — Wikipedia](https://en.wikipedia.org/wiki/Set_(mathematics))
- 📄 [Python docs — set types](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset)
- 📘 *Book of Proof* — Richard Hammack (free online), chapter 1 "Sets"
- 💻 Practice: [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) · [Intersection of Two Arrays](https://leetcode.com/problems/intersection-of-two-arrays/) · [Subsets](https://leetcode.com/problems/subsets/) (power set)

---

## 2. Propositional logic

**What it is (simple):** working with statements that are **true or false**, joined by connectives.

| Connective | Symbol | Python | True when |
|---|---|---|---|
| NOT | ¬p | `not p` | p is false |
| AND | p ∧ q | `p and q` | both true |
| OR | p ∨ q | `p or q` | at least one true |
| IMPLIES | p → q | `(not p) or q` | false **only** when p true and q false |
| IFF | p ↔ q | `p == q` | both same |

**De Morgan's laws** (very useful for simplifying conditions):
- `not (a and b)` = `(not a) or (not b)`
- `not (a or b)` = `(not a) and (not b)`

**Example:** "If it rains, I take an umbrella" (p → q). It's only a lie if it rains and I don't take one. If it doesn't rain, the statement is true whatever I do.

```python
# These two lines are equivalent (De Morgan):
if not (age >= 18 and has_id): print("deny")
if age < 18 or not has_id:     print("deny")
```

**Why it matters:** writing correct `if`/`while` conditions, simplifying them, SQL `WHERE` clauses, and understanding proofs ("contrapositive": p → q is the same as ¬q → ¬p).

**Remember it:** *"Implication is only false when a promise is broken: true start, false end."*

**Read more:**
- 📄 [Propositional calculus (Wikipedia)](https://en.wikipedia.org/wiki/Propositional_calculus) · [De Morgan's laws](https://en.wikipedia.org/wiki/De_Morgan%27s_laws)
- 📘 [MIT MCS book — "Propositional Formulas" chapter (free)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf)
- 🎥 [MIT OCW 6.042J lectures](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/)

---

## 3. Functions (in mathematics)

**What it is (simple):** a function maps **every input to exactly one output**. `f(x) = x²`.
- **Domain** = allowed inputs, **codomain** = possible outputs.
- **Injective (one-to-one):** different inputs → different outputs (no collisions).
- **Surjective (onto):** every possible output is hit.
- **Bijective:** both → it has an **inverse** (you can undo it).

**Example:**
- `f(x) = 2x` on integers: injective (no two inputs give the same output), not surjective (odd numbers are never hit).
- A **hash function** is *not* injective — two keys can give the same hash (a collision). Pigeonhole says it must happen.
- Encryption must be **bijective** — otherwise you couldn't decrypt.

**Why it matters:** hash functions, encoding/decoding (e.g. "Encode and Decode TinyURL" needs a reversible mapping), and in ML a model is a function from features to predictions.

**Remember it:** *"Function = one input, one output. Bijective = can undo."*

**Read more:**
- 📄 [Function (mathematics) — Wikipedia](https://en.wikipedia.org/wiki/Function_(mathematics)) · [Bijection](https://en.wikipedia.org/wiki/Bijection)
- 📘 *Book of Proof* — chapter "Functions"
- 💻 Practice: [Encode and Decode TinyURL](https://leetcode.com/problems/encode-and-decode-tinyurl/) · [Isomorphic Strings](https://leetcode.com/problems/isomorphic-strings/) (a bijection check!) · [Word Pattern](https://leetcode.com/problems/word-pattern/)

---

## 4. Relations and their properties

**What it is (simple):** a **relation** is a set of pairs saying which items are "related". Example: "is a friend of", "is less than", "follows on Twitter".

Key properties:
- **Reflexive:** everyone is related to themselves (a = a ✅, a < a ❌)
- **Symmetric:** if a~b then b~a (friendship ✅, "follows" ❌)
- **Transitive:** if a~b and b~c then a~c (< ✅, friendship ❌)
- **Equivalence relation** = reflexive + symmetric + transitive → splits items into **groups (equivalence classes)**.

**Example:** "Same remainder mod 3" is an equivalence relation → groups {0,3,6…}, {1,4,7…}, {2,5,8…}. "Is an anagram of" groups words: {eat, tea, ate}, {tan, nat}.

**Why it matters:** a relation **is a graph** (pairs = edges). Equivalence classes are exactly what **Union-Find** computes (connected components, "accounts merge"). Database tables are relations too.

**Remember it:** *"Relation = list of pairs = graph. Equivalence = clean groups."*

**Read more:**
- 📄 [Binary relation (Wikipedia)](https://en.wikipedia.org/wiki/Binary_relation) · [Equivalence relation](https://en.wikipedia.org/wiki/Equivalence_relation)
- 💻 Practice: [Group Anagrams](https://leetcode.com/problems/group-anagrams/) · [Accounts Merge](https://leetcode.com/problems/accounts-merge/) · [Number of Provinces](https://leetcode.com/problems/number-of-provinces/)

---

## 5. Principle of Mathematical Induction

**What it is (simple):** a way to prove something is true for **all** n, like knocking down dominoes:
1. **Base case:** prove it for n = 1 (the first domino falls).
2. **Inductive step:** prove "if it's true for n, it's true for n + 1" (each domino knocks the next).
→ Then it's true for every n.

**Example:** prove `1 + 2 + … + n = n(n+1)/2`.
- Base: n = 1 → 1 = 1·2/2 ✅
- Step: assume true for n. Then `1 + … + n + (n+1) = n(n+1)/2 + (n+1) = (n+1)(n+2)/2` ✅ — that's the formula for n+1.

**Why it matters:** **recursion is induction in code.** The base case of your recursion = base case of induction; trusting the recursive call = the inductive step. It's also how you argue a loop is correct (a "loop invariant": true before the loop, stays true each iteration, gives the answer at the end).

**Remember it:** *"First domino + each domino knocks the next = all fall."*

**Read more:**
- 📄 [Mathematical induction (Wikipedia)](https://en.wikipedia.org/wiki/Mathematical_induction)
- 📘 [MIT MCS book — "Induction" chapter (free)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf)
- 📘 CLRS chapter 2 — loop invariants (proof that insertion sort is correct)
- 🎥 Search YouTube: "3Blue1Brown induction" or "MIT 6.042 induction lecture"

---

## 6. Boolean algebra

**What it is (simple):** algebra with only two values, **1 (true)** and **0 (false)**, using AND, OR, NOT (and XOR). It's how digital circuits and bitwise operators work.

Useful laws: `x AND 1 = x`, `x OR 0 = x`, `x AND 0 = 0`, `x XOR x = 0`, `x XOR 0 = x`, plus De Morgan.

**Truth table for XOR:**
| a | b | a XOR b |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

**Example (bit tricks):**
```python
n = 12              # 1100
print(n & (n - 1))  # 8  (1000) → removes the lowest set bit
print(n & 1)        # 0  → even number check
mask = 0
mask |= 1 << 3      # set bit 3 (e.g. "item 3 is chosen")
print(bool(mask & (1 << 3)))  # True
```

**Why it matters:** bit manipulation problems, **bitmask** for subsets in DP, feature flags, and permissions (`read | write`). Every CPU is built from Boolean logic gates.

**Remember it:** *"XOR = 'different?'. Same bits cancel to 0."*

**Read more:**
- 📄 [Boolean algebra (Wikipedia)](https://en.wikipedia.org/wiki/Boolean_algebra)
- 🎥 [Nand2Tetris (free course: build a computer from logic gates)](https://www.nand2tetris.org/)
- 💻 Practice: [LeetCode Bit Manipulation tag](https://leetcode.com/tag/bit-manipulation/) · [Missing Number](https://leetcode.com/problems/missing-number/) · [Power of Two](https://leetcode.com/problems/power-of-two/) · [Reverse Bits](https://leetcode.com/problems/reverse-bits/)

---

## 📚 Whole-chapter resources
| Type | Resource | Why |
|---|---|---|
| 📘 Free | [MIT *Mathematics for Computer Science*](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) | The standard; proofs, logic, sets, relations |
| 🎥 Free | [MIT OCW 6.042J](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) | Lectures for the book |
| 📘 Free | *Book of Proof* — Richard Hammack | Gentlest intro to sets, logic, functions, proofs |
| 📘 Book | *Discrete Mathematics and Its Applications* — Rosen | Most examples and exercises |
| 🎥 Free | Gate Smashers / Neso Academy "Discrete Mathematics" playlists (YouTube) | Short Hindi/English videos, topic by topic |

## ✅ Self-check
1. Simplify `not (x > 5 or y == 0)` using De Morgan.
2. Is "is a sibling of" reflexive? symmetric? transitive?
3. Prove `2⁰ + 2¹ + … + 2ⁿ = 2ⁿ⁺¹ − 1` by induction.
4. Why must a hash function have collisions?
5. What does `n & (n − 1) == 0` tell you about n?
