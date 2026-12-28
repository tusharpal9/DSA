"""
Problem   : 62. Unique Paths
Link      : https://leetcode.com/problems/unique-paths/
Difficulty: Medium
Pattern   : Combinatorics (nCr) / 2D Grid DP
Solved on : 2026-12-25   Time taken: <min>   Hints used: yes/no
Revise on : day 3 2026-12-28 | day 7 2027-01-01 | day 21 2027-01-15
Companies : Google, Amazon, Meta, Microsoft, Bloomberg

Problem (in short)
------------------
A robot starts at the top-left of an m x n grid and can only move RIGHT or DOWN.
How many different paths reach the bottom-right corner?

Approach
--------
1. Brute force idea (if any) + why it's not optimal:
2. Optimal idea:
   (Hint from B_Combinatorics.md topic 3: every path has (m-1) downs and (n-1) rights.
    How many ways can you choose WHERE the downs go?)
   (Second way: DP — ways(r, c) = ways(r-1, c) + ways(r, c-1). Try both!)
3. Edge cases I checked:
4. Mistake I made / what to remember next time:

Time Complexity : O(...)
Space Complexity: O(...)

- **Permutation = order matters** (arrangements). Choosing r out of n in order: `nPr = n! / (n−r)!`
- **Combination = order doesn't matter** (selections). Choosing r out of n: `nCr = n! / (r! × (n−r)!)`
"""

import math
def unique_paths(m: int, n: int) -> int:
    # TODO: write your solution here
    
    return math.comb(m+n-2,m-1)


# ---------------------------------------------------------------------------
# Test cases — run this file directly (`python unique-paths.py`) to check.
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

    for i, (args, expected) in enumerate(test_cases, start=1):
        result = unique_paths(*args)
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {i}: {status} | got={result} expected={expected}")
