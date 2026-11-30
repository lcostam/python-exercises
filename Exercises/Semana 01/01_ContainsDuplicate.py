"""

Given an integer array nums, return true if any value appears more than once in the array, otherwise return false.

Example 1:

Input: nums = [1, 2, 3, 3]

Output: true
"""

def contains_duplicate(nums):
    values ={}

    for n in nums:
        values[n] = values.get(n, 0) + 1

    print(bool(list(filter(lambda y: y>1,values.values()))))

contains_duplicate([1, 2, 4, 3])