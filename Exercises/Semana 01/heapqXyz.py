import heapq
from collections import Counter

lista = [ 1, 58, 95, 45, 17, 23, 12, 9, 3, 5, 7, 8, 10]
heapq.heapify(lista)
#print(lista)

nums = [1,2,2,2,3,3,3,3]
k = 2

def topK_frequency(nums, k):
    nums = (Counter(nums))
    print(nums)

    for i in nums:
        print(nums[i])
    retorno = heapq.nlargest(k, nums, key=lambda x:nums[x])
    return retorno 



print(topK_frequency(nums, k))