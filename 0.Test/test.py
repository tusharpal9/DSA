from typing import List
def find_duplicate(nums: List[int]) -> int:
    # TODO: write your solution here (start with the set approach)
    '''
    seen = set()
    for num in nums:
        if num in seen:
            return num
        seen.add(num) 
    '''
    length = len(nums)
    for i in range(length-1):
        if nums[i]==nums[i+1]:
            return nums[i]
nums=[1, 3, 4, 2, 2]
result = find_duplicate(list(nums))
print(result)