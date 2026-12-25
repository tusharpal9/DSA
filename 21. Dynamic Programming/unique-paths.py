"""
Problem   : 62. Unique Paths
Link      : https://leetcode.com/problems/unique-paths/
Difficulty: Medium
Pattern   : Combinatorics (nCr) / 2D Grid DP
Solved on : 2026-12-25   Time taken: ~2 hours (incl. deep-dive)   Hints used: yes
Revise on : day 3 2026-12-28 | day 7 2027-01-01 | day 21 2027-01-15
Companies : Google, Amazon, Meta, Microsoft, Bloomberg
LeetCode  : Accepted 25 Dec 2026 — 70/70 tests, 0 ms (beats 100%), 19.13 MB (beats 70.54%)

Problem (in short)
------------------
A robot starts at the top-left of an m x n grid and can only move RIGHT or DOWN.
How many different paths reach the bottom-right corner?

Example: 2 x 3 grid → 3 paths:  R R D | R D R | D R R

Approach
--------
1. Brute force idea + why it's not optimal:
   Recursion: from each cell try Right and Down until the end is reached.
   paths(r, c) = paths(r+1, c) + paths(r, c+1). The same cells are recomputed
   again and again (overlapping subproblems) → O(2^(m+n)) time → TLE on (23, 12).

2. Optimal idea A — Combinatorics (my submitted solution):
   Every path has exactly (m-1) Downs and (n-1) Rights = (m+n-2) moves in total.
   A path is decided only by WHICH of those moves are Downs.
   → answer = C(m+n-2, m-1)        e.g. 3x7: C(8, 2) = 28
   Grid symmetry: C(m+n-2, m-1) == C(m+n-2, n-1), so 3x7 and 7x3 give the same answer.

   Optimal idea B — DP (asked when interviewer says "no formula"):
   A cell can only be reached from the cell ABOVE or the cell on the LEFT.
   ways(r, c) = ways(r-1, c) + ways(r, c-1); first row and first column are all 1.
       1 | 1 | 1
       1 | 2 | 3
       1 | 3 | 6   ← answer for 3x3
   Space trick: keep only ONE row: row[c] += row[c-1]
   (row[c] still holds "above", row[c-1] is already the new "left").

   nCr from scratch (if math.comb is not allowed):
   res = res * (n - i + 1) // i  for i = 1..k, with k = min(r, n-r).
   Multiply FIRST, then divide → always exact, keeps numbers small.

3. Edge cases I checked:
   m = 1 or n = 1 → only one straight path (1). m = n = 1 → start is the end (1).
   Big grid (23, 12) → plain recursion is too slow; formula/DP are instant.

4. Mistake I made / what to remember next time:
   Grid paths with only Right/Down moves and no obstacles = choose positions of the Downs.
   With obstacles (LeetCode 63) the formula breaks → use DP.
   Time-box: 25 min solving + max 20 min deep-dive.

Time Complexity : formula O(min(m, n)) | DP O(m * n)
Space Complexity: formula O(1)         | DP O(n) with one row
"""

import math


def unique_paths(m: int, n: int) -> int:
    """Combinatorics: choose which (m-1) of the (m+n-2) moves are Downs."""
    return math.comb(m + n - 2, m - 1)


def unique_paths_dp(m: int, n: int) -> int:
    """1D DP: row[c] = ways from above (old row[c]) + ways from left (row[c-1])."""
    row = [1] * n                  # first row: only one way to reach each cell
    for _ in range(1, m):
        for c in range(1, n):
            row[c] += row[c - 1]
    return row[-1]


def n_c_r(n: int, r: int) -> int:
    """nCr without math.comb: multiply first, then divide, at each step."""
    if r < 0 or r > n:
        return 0
    k = min(r, n - r)              # symmetry: C(n, r) == C(n, n-r)
    res = 1
    for i in range(1, k + 1):
        res = res * (n - i + 1) // i
    return res


def unique_paths_from_scratch(m: int, n: int) -> int:
    return n_c_r(m + n - 2, m - 1)


# ---------------------------------------------------------------------------
# Test cases — run this file directly (`python unique-paths.py`) to check.
# All three approaches must give the same answer.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_cases = [
        # ((m, n), expected_output)
        ((3, 7), 28),          # LeetCode example 1
        ((3, 2), 3),           # LeetCode example 2
        ((1, 1), 1),           # edge: start = end
        ((1, 10), 1),          # edge: single row, only one path
        ((10, 10), 48620),
        ((23, 12), 193536720), # big case: plain recursion without memo is too slow here
    ]

    for fn in (unique_paths, unique_paths_dp, unique_paths_from_scratch):
        print(f"--- {fn.__name__} ---")
        for i, (args, expected) in enumerate(test_cases, start=1):
            result = fn(*args)
            status = "PASS" if result == expected else "FAIL"
            print(f"Test {i}: {status} | got={result} expected={expected}")
