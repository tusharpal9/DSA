# 1. Logic Building — Programming Fundamentals & Problem-Solving Mindset

> **Goal:** Before DSA patterns, you need raw "code fluency" — translating a thought into working code fast, without googling syntax. This is the #1 gap for experienced folks coming from Python/Data Science background who never did hardcore CP/SDE-style coding.

## 🎯 Why this matters for you specifically
You have 5+ yrs Python + ~2 yrs old C. Your Python is strong for scripting/ML, but interview coding needs: fast I/O, manual data structure manipulation (no pandas/numpy shortcuts), dry-running code on paper/whiteboard, and thinking in O() from the first line. This folder rebuilds that muscle.

---

## 📚 1.1 Concepts (`1.Concepts/`)
Core building blocks to refresh (map to your existing `1.md`, `Maths for Computer Science.docs`):

- Variables, data types, operators, type casting, mutability (Python specifics: lists vs tuples, is vs ==, shallow vs deep copy)
- Conditionals & loops — writing them optimally (avoid nested loops when not needed)
- Functions, recursion basics, default/keyword args, `*args`/`**kwargs`
- Input/Output handling for competitive judges (`sys.stdin`, fast I/O in Python)
- Pseudocode writing — practice converting English → pseudocode → code
- **Discrete Math for CS** (your `Maths for Computer Science.docs` — align with MIT 6.042J):
  - Propositional logic, proofs, induction
  - Sets, relations, functions
  - Combinatorics & counting (permutations, combinations, pigeonhole)
  - Basic probability (crucial — you already know this from DS, just formalize it)
  - Number theory basics: GCD/LCM, modular arithmetic, primes (sieve)
  - Graph theory intro (foundation for later Graph module)

### Best Resources
- 📘 **MIT 6.042J Mathematics for Computer Science** (free, MIT OCW) — the gold standard: https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/
- 📘 *Discrete Mathematics and Its Applications* — Kenneth Rosen (book, best reference depth)
- 🎥 **Abdul Bari** YouTube — Discrete Math & core CS intuition explained visually
- 🎥 **CS50 (Harvard, free, edX/YouTube)** — best for rebuilding programming fundamentals & thinking like a computer scientist
- 💻 **Python for competitive coding**: [CP-Algorithms](https://cp-algorithms.com/) for fast I/O templates

---

## 📚 1.2 Problem Progression (`2.Basic Problems/` → `5.Hard Problems/`)

Work strictly in this order. Do NOT skip to Medium/Hard before Basic/Easy is fluent — you're rebuilding syntax speed, not just logic.

### `2.Basic Problems/` — Syntax fluency (aim: 40-50 problems, <10 min each)
- FizzBuzz variants, number reversal, palindrome check, prime check, Armstrong/perfect numbers
- Pattern printing (stars/pyramids/diamonds) — trains nested loop control
- Simple math: factorial, Fibonacci (iterative), GCD/LCM, digit sum
- String basics: reverse, case conversion, vowel/consonant count, anagram check (brute force)
- Array basics: max/min, sum, reverse in place, rotate by 1

**Resource:** [HackerRank "30 Days of Code"](https://www.hackerrank.com/domains/tutorials/30-days-of-code) · [GfG Basic Programming](https://www.geeksforgeeks.org/basic-coding-problems/)

### `3.Easy Problems/` — Apply basic patterns
- LeetCode Easy tag (100+ solved target): [leetcode.com/problemset/?difficulty=EASY](https://leetcode.com/problemset/?difficulty=EASY)
- Focus problems: `two-sum`, `valid-parentheses`, `best-time-to-buy-and-sell-stock`, `reverse-linked-list`, `merge-two-sorted-lists`, `maximum-subarray`, `climbing-stairs`, `valid-anagram`, `contains-duplicate`

### `4.Medium Problems/` — Multi-step logic, combining 2+ concepts
- `3sum`, `group-anagrams`, `product-of-array-except-self`, `set-matrix-zeroes`, `spiral-matrix`, `rotate-image`, `top-k-frequent-elements`, `course-schedule`, `number-of-islands`

### `5.Hard Problems/` — Once patterns folders (Array→DP) are ~70% done
- `median-of-two-sorted-arrays`, `trapping-rain-water`, `merge-k-sorted-lists`, `word-ladder`, `regular-expression-matching`, `n-queens`, `edit-distance`

> Tip: don't solve Hard problems in isolation this early — come back once you finish the topic-wise folders (3–23). This folder is a **warm-up track**, run in parallel with Complexities + Array in week 1-2 of your plan.

---

## 🌍 Best Overall Problem-Solving Resources (Free + Paid)
| Type | Resource | Why |
|---|---|---|
| Free | [NeetCode Roadmap](https://neetcode.io/roadmap) | Best structured free DSA path with video solutions |
| Free | [Striver's A2Z DSA Sheet](https://takeuforward.org/strivers-a2z-dsa-course/strivers-a2z-dsa-course-sheet-2) | Most detailed India-oriented sheet, step-by-step |
| Free | [CSES Problem Set](https://cses.fi/problemset/) | Best for CP-style rigor once comfortable |
| Paid | [NeetCode Pro](https://neetcode.io/pro) | Structured, spaced-repetition style tracking, company tags |
| Paid | [AlgoExpert](https://www.algoexpert.io/) | Clean explanations + mock interview simulator |
| Paid | [Educative — Grokking the Coding Interview](https://www.educative.io/courses/grokking-the-coding-interview) | Pattern-based teaching (matches this repo's folder structure!) |
| Book | *Cracking the Coding Interview* — Gayle Laakmann McDowell | Interview-format practice + behavioral prep |
| Book | *Elements of Programming Interviews (Python)* | Harder, more rigorous problems, great for top-tier prep |

---

## ✅ Mastery Checklist
- [ ] Can write any Basic-level program in <5 min without IDE autocomplete
- [ ] Solved 50+ Easy, 30+ Medium from LeetCode
- [ ] Comfortable with Python fast I/O (`sys.stdin.readline`, `sys.stdout.write`)
- [ ] Can explain Big-O of your own code out loud while writing it
- [ ] Refreshed discrete math: proofs by induction, basic combinatorics, modular arithmetic
