"""
Problem   : <Problem Name>
Link      : <LeetCode / GfG / CSES URL>
Difficulty: Easy | Medium | Hard | Extra-Hard
Pattern   : <e.g. Two Pointer, Sliding Window, Kadane's, Binary Search on Answer>
Solved on : <YYYY-MM-DD>   Time taken: <min>   Hints used: yes/no
Revise on : day 3 <date> | day 7 <date> | day 21 <date>
Companies : <tags from LeetCode/NeetCode, if any>

Approach
--------
1. Brute force idea (if any) + why it's not optimal:
2. Optimal idea:
3. Edge cases I checked:
4. Mistake I made / what to remember next time:

Time Complexity : O(...)
Space Complexity: O(...)
"""

from typing import List, Optional


def solution(*args):
    """Replace signature/params to match the actual problem."""
    pass


# ---------------------------------------------------------------------------
# Test cases — run this file directly (`python <file>.py`) to sanity-check.
# Keep at least: 1 normal case, 1 edge case (empty/None/single element),
# 1 case that would break the brute-force but not the optimal solution.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_cases = [
        # (input_args, expected_output)
    ]

    for i, (args, expected) in enumerate(test_cases, start=1):
        result = solution(*args)
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {i}: {status} | got={result} expected={expected}")
