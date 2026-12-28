"""
Problem   : 509. Fibonacci Number
Link      : https://leetcode.com/problems/fibonacci-number/
Difficulty: Easy
Pattern   : Recurrence relation / 1D Dynamic Programming
Solved on : 2026-12-27   Time taken: <min>   Hints used: yes/no
Revise on : day 3 2026-12-30 | day 7 2027-01-03 | day 21 2027-01-17
Companies : Amazon, Google, Microsoft, Apple

Problem (in short)
------------------
F(0) = 0, F(1) = 1, and F(n) = F(n-1) + F(n-2) for n > 1.
Given n, return F(n).   Sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21, ...

Approach
--------
1. Brute force idea + why it's not optimal:
   (Hint: the recursion is given in the problem. Write it directly — which
    recurrence from today's videos describes its time? T(n) = 2T(n-1) + 1?)
2. Optimal idea:
   (Hint: almost the same as climbing-stairs.py — only the starting values differ.
    Compare: climbing stairs starts 1, 2 ... Fibonacci starts 0, 1 ...)
3. Edge cases I checked:
4. Mistake I made / what to remember next time:

Time Complexity : O(...)
Space Complexity: O(...)
"""


def fib(n: int) -> int:
    if n <= 1:
        return n
        
    prev2=0
    prev1=1

    for _ in range(2,n+1):
        current =prev1 + prev2
        prev2 = prev1
        prev1 = current
    return prev1

if __name__ == "__main__":
    test_cases = [
        # (n, expected_output)
        (0, 0),          # edge: F(0)
        (1, 1),          # edge: F(1)
        (2, 1),          # LeetCode example 1
        (3, 2),          # LeetCode example 2
        (4, 3),          # LeetCode example 3
        (30, 832040),    # largest allowed n
    ]

    for i, (n, expected) in enumerate(test_cases, start=1):
        result = fib(n)
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {i}: {status} | got={result} expected={expected}")
