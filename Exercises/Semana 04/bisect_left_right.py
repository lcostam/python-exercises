from bisect import bisect_left, bisect_right, insort

nums = [1, 3, 5, 5, 5, 9, 12]

print(bisect_left(nums, 5))     # Posição 2, devidoa usar left
print(bisect_right(nums, 5))    # Posição 5, right , após último valor repetido
print(bisect_left(nums, 4))     # Posição 2
print(bisect_left(nums, 100))   # Posição 7 

i = bisect_left(nums, 9) # Retorna a posição do número 9 -> 5
print(i < len(nums) and nums[i] == 9)   # O 9 existe (TRUE)

insort(nums, 20)
print(nums)

def search( nums: list[int], target: int) -> int:
        i = bisect_left(nums, target)
        if i < len(nums) and target == nums[i]:
            return i

        return -1

print(search(nums, 1))