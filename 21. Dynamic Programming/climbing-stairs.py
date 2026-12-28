"""
Problem   : 70. Climbing Stairs
Link      : https://leetcode.com/problems/climbing-stairs/
Difficulty: Easy
Pattern   : Recurrence relation / 1D Dynamic Programming (Fibonacci)
Solved on : 2026-12-27   Time taken: <min>   Hints used: yes/no
Revise on : day 3 2026-12-30 | day 7 2027-01-03 | day 21 2027-01-17
Companies : Amazon, Google, Microsoft, Apple, Adobe

Problem (in short)
------------------
A staircase has n steps. Each move you climb 1 step or 2 steps.
How many different ways can you reach the top?
Example: n = 3 → 3 ways: (1+1+1), (1+2), (2+1)

Approach
--------
1. Brute force idea + why it's not optimal:
   (Hint: plain recursion ways(n) = ways(n-1) + ways(n-2) works, but each call
    makes TWO calls → like T(n) = 2T(n-1) + 1 from today's recurrence videos.
    What is its time complexity? Try n = 45 and see how slow it is.)
2. Optimal idea:
   (Hint: think about your LAST move. You arrived at step n either from step n-1
    (a 1-step) or from step n-2 (a 2-step). So ways(n) = ways(n-1) + ways(n-2).
    Store answers so each one is computed only once — that's DP.
    Bonus: you only ever need the last TWO values.)
3. Edge cases I checked:
4. Mistake I made / what to remember next time:

Time Complexity : O(...)
Space Complexity: O(...)
"""


def climb_stairs(n: int) -> int:
    if n <= 2:
        return n
    prev2 = 1
    prev1 = 2

    for i in range(3, n+1):
        current = prev1 + prev2
        prev2 = prev1
        prev1 = current
    return prev1

# ---------------------------------------------------------------------------
# Test cases — run this file directly to check.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_cases = [
        # (n, expected_output)
        (1, 1),           # edge: one step, one way
        (2, 2),           # LeetCode example 1: (1+1), (2)
        (3, 3),           # LeetCode example 2
        (5, 8),
        (10, 89),
        (45, 1836311903), # largest allowed n: plain recursion is far too slow here
    ]

    for i, (n, expected) in enumerate(test_cases, start=1):
        result = climb_stairs(n)
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {i}: {status} | got={result} expected={expected}")
