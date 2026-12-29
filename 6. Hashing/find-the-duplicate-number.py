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


def find_duplicate_set(nums: List[int]) -> int:
    # ---------------------------------------------------------------
    # Approach 1: HASH SET  (solved 26 Dec)
    # Idea  : walk through nums; if a number is already in the set,
    #         it is the duplicate. Otherwise add it.
    # Time  : O(n)       -> one pass, set lookup/insert is O(1)
    # Space : O(n)       -> the set can hold up to n numbers
    # Input : NOT modified ✅
    # ---------------------------------------------------------------
    seen = set()
    for num in nums:
        if num in seen:
            return num
        seen.add(num)


def find_duplicate_sort(nums: List[int]) -> int:
    # ---------------------------------------------------------------
    # Approach 2: SORT + COMPARE NEIGHBOURS  (Day-3 revision, 29 Dec)
    # Idea  : after sorting, equal numbers sit next to each other,
    #         so compare s[i] with s[i+1].
    #         (My first try on 26 Dec compared neighbours WITHOUT
    #          sorting -> failed on [3, 1, 3, 4, 2].)
    # Time  : O(n log n) -> sorting dominates
    # Space : O(1) extra (Python's Timsort may use up to O(n) inside)
    # Input : MODIFIED ❌ -> s = nums is NOT a copy, both names point
    #         to the same list, so s.sort() also reorders nums.
    #         LeetCode says "do not modify nums".
    #         Fix: s = sorted(nums) -> new list, but then space is O(n).
    # ---------------------------------------------------------------
    s = nums
    s.sort()
    for i in range(0, len(s) - 1):
        if s[i] == s[i + 1]:
            return s[i]


# Which one to use in an interview?
#   Set  -> fastest, O(n) time, keeps input safe (best default answer)
#   Sort -> O(n log n), changes input; mention it as an alternative
#   Follow-up (O(1) space, no modify): binary search on the answer,
#   count numbers <= mid (pigeonhole) -> try on Day-7 revision, 2 Jan.
find_duplicate = find_duplicate_set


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

    for fn in (find_duplicate_set, find_duplicate_sort):
        print(f"--- {fn.__name__} ---")
        for i, (nums, expected) in enumerate(test_cases, start=1):
            result = fn(list(nums))
            status = "PASS" if result == expected else "FAIL"
            print(f"Test {i}: {status} | got={result} expected={expected}")
