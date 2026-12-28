"""
Problem   : 1137. N-th Tribonacci Number
Link      : https://leetcode.com/problems/n-th-tribonacci-number/
Difficulty: Easy
Pattern   : Recurrence relation / 1D Dynamic Programming
Solved on : 2026-12-27   Time taken: <min>   Hints used: yes/no
Revise on : day 3 2026-12-30 | day 7 2027-01-03 | day 21 2027-01-17
Companies : Amazon, Google

Problem (in short)
------------------
T(0) = 0, T(1) = 1, T(2) = 1, and T(n) = T(n-1) + T(n-2) + T(n-3) for n > 2.
Given n, return T(n).   Sequence: 0, 1, 1, 2, 4, 7, 13, 24, ...

Approach
--------
1. Brute force idea + why it's not optimal:
   (Hint: plain recursion now makes THREE calls each time. How fast does that grow?)
2. Optimal idea:
   (Hint: same as Fibonacci, but keep the last THREE values instead of two.)
3. Edge cases I checked:
4. Mistake I made / what to remember next time:

Time Complexity : O(...)
Space Complexity: O(...)
"""


def tribonacci(n: int) -> int:
    # TODO: write your solution here
    pass


if __name__ == "__main__":
    test_cases = [
        # (n, expected_output)
        (0, 0),              # edge: T(0)
        (1, 1),              # edge: T(1)
        (2, 1),              # edge: T(2)
        (4, 4),              # LeetCode example 1: 0+1+1=2, 1+1+2=4
        (25, 1389537),       # LeetCode example 2
        (37, 2082876103),    # largest allowed n
    ]

    for i, (n, expected) in enumerate(test_cases, start=1):
        result = tribonacci(n)
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {i}: {status} | got={result} expected={expected}")
