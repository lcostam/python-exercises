''' 
 Input: 
nums = [3,4,5,6], target = 7

Output: [0,1] 
'''
nums = [5,5]
target = 10
idx = {}
retorno = []
seen = {}
for i, n in enumerate(nums):
    diff = target - n

    if diff in seen:
        print([seen[diff], i])

    
    seen[n] = i
    


      