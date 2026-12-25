# 📊 Progress Tracker — Month 1 (24 Dec 2026 – 23 Jan 2027)

## 🗓️ Weekly Plan
| Week | Dates | DSA | Parallel track |
|---|---|---|---|
| 1 | 24 – 30 Dec | Python Basics revision (notebooks 1-7), 10-15 Basic problems, Big-O basics | Read `INDEX.md` + folder 25 intro; list your 2 deep-dive projects |
| 2 | 31 Dec – 6 Jan | `3. Array` Easy + first Mediums | Chip Huyen *Designing ML Systems* ch. 1 |
| 3 | 7 – 13 Jan | `3. Array` Mediums + `4. Searching` | Write 1 RAG system design doc (folder 25) |
| 4 | 14 – 23 Jan | `6. Hashing` + `5. Sorting` (light) + revision of weeks 1-3 | Draft 5 STAR stories (folder 27) |

## 🔥 Streak Log (one commit = one ✅)
| Week | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
|---|---|---|---|---|---|---|---|
| 1 | | | | ✅ 24 Dec | ✅ 25 Dec | | |
| 2 | | | | | | | |
| 3 | | | | | | | |
| 4 | | | | | | | |

> Sunday review: also open [`SYNC.md`](SYNC.md) and update the matching Google Doc / repo folder.

## 🔁 Revision Queue (re-solve without looking on day 3, 7, 21)
| Problem | Solved on | Day 3 | Day 7 | Day 21 |
|---|---|---|---|---|
| [unique-paths](21.%20Dynamic%20Programming/unique-paths.py) (hints used) | 25 Dec | ⬜ 28 Dec | ⬜ 1 Jan | ⬜ 15 Jan |

---

> Convention: for each problem you attempt, create a file **inside that topic's folder** named `<slug>.py` (e.g. `3. Array/two-sum.py`), starting from the `_templates/solution_template.py` template. Then check it off here.
>
> Update the **Status** column: ⬜ Not started → 🔵 In progress → ✅ Solved (optimal) → 🔁 Needs revisit (solved but slow/looked at hints)

Legend: **D** = Difficulty (E/M/H/X=Extra-Hard)

---

## 1. Logic Building
| Status | Problem / Task | D | Notes |
|---|---|---|---|
| ⬜ | Revise Python Basics notebooks 1-7 (run every cell) | E | done = can explain each cell |
| ⬜ | 10-15 Basic syntax problems (`2.Basic Problems/`) | E | reverse, palindrome, prime, GCD, digit sum |
| ⬜ | 10-15 Easy LeetCode warm-ups (`3.Easy Problems/`) | E | valid-parentheses, climbing-stairs, valid-anagram |
| ⬜ | Python toolkit: Counter, defaultdict, deque, heapq, bisect, lru_cache | - | 1 small example each |
| ⬜ | (Optional) Discrete math basics: combinatorics, modular arithmetic | - | only if time allows |

## 2. Learn about Complexities
| Status | Topic | Notes |
|---|---|---|
| ⬜ | Big-O / Big-Θ / Big-Ω definitions | |
| ⬜ | Solve 5 recurrence relations by hand | T(n)=2T(n/2)+n, T(n)=T(n-1)+n, etc. |
| ⬜ | Master Theorem — all 3 cases memorized | |
| ⬜ | Amortized analysis (dynamic array append) | |
| ⬜ | (Optional) P vs NP definitions | one-line understanding is enough |

## 3. Array
| Status | Problem | D | Notes |
|---|---|---|---|
| ⬜ | two-sum | E | |
| ⬜ | best-time-to-buy-and-sell-stock | E | |
| ⬜ | maximum-subarray | E | Kadane's |
| ⬜ | majority-element | E | Moore's voting |
| ⬜ | 3sum | M | |
| ⬜ | container-with-most-water | M | |
| ⬜ | product-of-array-except-self | M | |
| ⬜ | next-permutation | M | |
| ⬜ | merge-intervals | M | |
| ⬜ | sort-colors | M | Dutch flag |
| ⬜ | rotate-image | M | |
| ⬜ | subarray-sum-equals-k | M | |
| ⬜ | kth-largest-element-in-an-array | M | Quickselect |
| ⬜ | first-missing-positive | H | |
| ⬜ | trapping-rain-water | H | |
| ⬜ | median-of-two-sorted-arrays | H | |

## 4. Searching Algorithms
| Status | Problem | D | Notes |
|---|---|---|---|
| ⬜ | binary-search | E | template first |
| ⬜ | search-insert-position | E | |
| ⬜ | search-a-2d-matrix | M | |
| ⬜ | search-in-rotated-sorted-array | M | |
| ⬜ | find-minimum-in-rotated-sorted-array | M | |
| ⬜ | find-peak-element | M | |
| ⬜ | koko-eating-bananas | M | binary search on answer |
| ⬜ | capacity-to-ship-packages-within-d-days | M | binary search on answer |
| ⬜ | median-of-two-sorted-arrays | H | partition-based |
| ⬜ | split-array-largest-sum | H | binary search on answer |

## 5. Sorting Algorithm
| Status | Task | Notes |
|---|---|---|
| ⬜ | Implement Insertion sort once (skip Bubble/Selection repeats) | |
| ⬜ | Implement Merge Sort from scratch | + count inversions variant |
| ⬜ | Implement Quick Sort (random pivot + 3-way partition) | |
| ⬜ | Implement Heap Sort from scratch | |
| ⬜ | Implement Counting Sort (Radix optional) | |
| ⬜ | merge-sorted-array | E |
| ⬜ | kth-largest-element-in-an-array (quickselect) | M |
| ⬜ | sort-list | M |
| ⬜ | (Optional) count-of-smaller-numbers-after-self | H |

## 6. Hashing
| Status | Problem | D | Notes |
|---|---|---|---|
| ⬜ | two-sum (hashmap approach) | E | |
| ⬜ | valid-anagram | E | |
| ⬜ | group-anagrams | M | |
| ⬜ | top-k-frequent-elements | M | |
| ⬜ | subarray-sum-equals-k | M | |
| ⬜ | longest-consecutive-sequence | M | |
| ⬜ | lru-cache | M | design |
| ⬜ | Implement a HashMap from scratch (chaining + resize) | M | good for LLD rounds |
| ⬜ | (Optional) lfu-cache | H | after LRU is easy |
| ⬜ | (Optional) Consistent Hashing ring | X | do it in Month 3 with System Design |

---

## 📈 Weekly Review (fill in every Sunday)
| Week | Problems solved | Revised | Design/ML work done | Weak areas found | Plan for next week |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |

---
Next tracker (around 20 Jan): create `PROGRESS.md` sections for Month 2 (Two Pointer → Deque) once Month 1 is ~70% done — copy this file's format and pull problems from each folder's `INDEX.md`.
