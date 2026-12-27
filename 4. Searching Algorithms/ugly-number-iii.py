"""
Problem   : 1201. Ugly Number III
Link      : https://leetcode.com/problems/ugly-number-iii/
Difficulty: Medium
Pattern   : Inclusion-Exclusion (count) + Binary Search on Answer
Solved on : 2026-12-27   Time taken: <min>   Hints used: yes/no
Revise on : day 3 2026-12-30 | day 7 2027-01-03 | day 21 2027-01-17
Companies : Amazon, Google

Problem (in short)
------------------
An "ugly number" here = a positive integer divisible by a OR b OR c.
Return the n-th ugly number.
Example: n = 3, a = 2, b = 3, c = 5 → ugly numbers 2, 3, 4, 5, 6, ... → 3rd is 4.

Why it's tricky: n can be 10^9, so listing numbers one by one is far too slow.

Approach
--------
1. Brute force idea + why it's not optimal:

2. Optimal idea (two parts):
   Part A — COUNT with Inclusion-Exclusion (B_Combinatorics.md topic 5):
     How many numbers in 1..x are divisible by a or b or c?
     count(x) = x//a + x//b + x//c
              - x//lcm(a,b) - x//lcm(b,c) - x//lcm(a,c)
              + x//lcm(a,b,c)
     (Same as "numbers 1-100 divisible by 2 or 3 = 50 + 33 - 16" from the notes,
      but with 3 sets: add singles, subtract pairs, add back the triple.)

   Part B — FIND the smallest x with count(x) >= n using BINARY SEARCH.
     count(x) only goes up as x goes up, so binary search works.
     Search range: 1 .. 2 * 10^9 (LeetCode says the answer is within this).
     (Binary search is in folder 4 — if you haven't learned it yet, solve
      Part A first and ask for help with Part B.)

3. Edge cases I checked:
4. Mistake I made / what to remember next time:

Time Complexity : O(...)
Space Complexity: O(...)
"""

from math import lcm


def count_ugly(x: int, a: int, b: int, c: int) -> int:
    """Part A: how many numbers in 1..x are divisible by a, b or c."""
    '''
    nums=[]
    hightest_number = x * max(a,b,c)
    lowest_number = min(a,b,c)

    for i in range(lowest_number,hightest_number+1):
        if ((i%a==0) or (i%b==0) or (i%c==0)):
            nums.append(i)
    return nums
    '''
    ab = lcm(a,b)
    bc = lcm(b,c)
    ac = lcm(a,c)
    abc= lcm(a,b,c)

    return((x//a)+(x//b)+(x//c)-(x//ab)-(x//bc)-(x//ac)+(x//abc))

def nth_ugly_number(n: int, a: int, b: int, c: int) -> int:
    """Part B: smallest x such that count_ugly(x) >= n (binary search)."""
    left = 1
    right = 2 * 10**9
    print('right',right)
    while left < right:
        mid = ((left+right)//2)
        if  count_ugly(mid,a,b,c) < n:
            left = mid +1
        else:
            right=mid
    return left


# ---------------------------------------------------------------------------
# Test cases — run this file directly to check.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # Part A check first: count_ugly
    count_tests = [
        ((10, 2, 3, 5), 8),      # 2,3,4,5,6,8,9,10
        ((100, 2, 3, 100), 67),  # same as the notes' 2-or-3 example (100 adds nothing new)
    ]
    for i, (args, expected) in enumerate(count_tests, start=1):
        result = count_ugly(*args)
        status = "PASS" if result == expected else "FAIL"
        print(f"count Test {i}: {status} | got={result} expected={expected}")

    # Part B: full problem
    test_cases = [
        # ((n, a, b, c), expected_output)
        ((3, 2, 3, 5), 4),                              # LeetCode example 1
        ((4, 2, 3, 4), 6),                              # LeetCode example 2
        ((5, 2, 11, 13), 10),                           # LeetCode example 3
        ((1, 2, 3, 5), 2),                              # edge: first ugly number
        ((10, 2, 3, 5), 14),
        ((1000000000, 2, 217983653, 336916467), 1999999984),  # huge n: brute force impossible
    ]
    for i, (args, expected) in enumerate(test_cases, start=1):
        result = nth_ugly_number(*args)
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {i}: {status} | got={result} expected={expected}")
