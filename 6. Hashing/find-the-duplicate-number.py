"""
Problem   : 287. Find the Duplicate Number
Link      : https://leetcode.com/problems/find-the-duplicate-number/
Difficulty: Medium
Pattern   : Pigeonhole principle / Hashing (set) / Binary search on answer / Floyd's cycle
Solved on : 2026-12-26   Time taken: <min>   Hints used: yes/no
Revise on : day 3 2026-12-29 | day 7 2027-01-02 | day 21 2027-01-16
Companies : Amazon, Google, Microsoft, Meta, Bloomberg

Problem (in short)
------------------
nums has n + 1 integers, each between 1 and n. Exactly one number repeats
(it may repeat more than once). Return that number.

Why a duplicate MUST exist (Pigeonhole — B_Combinatorics.md topic 4):
n + 1 numbers (pigeons) but only n possible values (holes) → at least two share a value.

Approach
--------
1. Brute force idea + why it's not optimal:
2. Optimal idea:
   Step 1 (easy, do this first): use a set — O(n) time, O(n) space.
   Step 2 (follow-up, only if time): LeetCode asks for O(1) extra space and NOT changing nums.
           Hint: count how many numbers are <= mid. If count > mid, the duplicate is in [1, mid]
           (pigeonhole again!) → binary search.
3. Edge cases I checked:
4. Mistake I made / what to remember next time:

Time Complexity : O(...)
Space Complexity: O(...)
"""

from typing import List


def find_duplicate(nums: List[int]) -> int:
    # TODO: write your solution here (start with the set approach)
    '''
    length = len(nums)
    for i in range(length-1):
        if nums[i]==nums[i+1]:
            return nums[i]
    '''
    seen = set()
    for num in nums:
        if num in seen:
            return num
        seen.add(num) 



# ---------------------------------------------------------------------------
# Test cases — run this file directly to check.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_cases = [
        # (nums, expected_output)
        ([1, 3, 4, 2, 2], 2),        # LeetCode example 1
        ([3, 1, 3, 4, 2], 3),        # LeetCode example 2
        ([3, 3, 3, 3, 3], 3),        # LeetCode example 3: repeats many times
        ([1, 1], 1),                 # edge: smallest input (n = 1)
        ([2, 5, 9, 6, 9, 3, 8, 9, 7, 1, 4], 9),
    ]

    for i, (nums, expected) in enumerate(test_cases, start=1):
        result = find_duplicate(list(nums))
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {i}: {status} | got={result} expected={expected}")
