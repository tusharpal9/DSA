from math import lcm

# x = 10
# a = 2 
# b = 3
# c = 5
#((10, 2, 3, 5), 8),
# ((3, 2, 3, 5), 4)
#`Three sets: |A ∪ B ∪ C| = |A| + |B| + |C| − |A ∩ B| - |A ∩ C| - |B ∩ C| + |A ∩ B ∩ C|`
def count_ugly(x: int, a: int, b: int, c: int) -> int:

    ab = lcm(a,b)
    bc = lcm(b,c)
    ac = lcm(a,c)
    abc= lcm(a,b,c)
    # print('ab',ab)

    result1=((x//a)+(x//b)+(x//c)-(x//ab)-(x//bc)-(x//ac)+(x//abc))
    print(result1)
    return result1

def nth_ugly_number(n: int, a: int, b: int, c: int) -> int:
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

result1=nth_ugly_number(n = 4, a = 2, b = 3, c = 4)
print()
print(result1)