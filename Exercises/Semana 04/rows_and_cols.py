from collections import defaultdict

board = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]


rows = []
cols = []

for r in board:
    print (r)
   
cols = [list(col) for col in zip(*board)]
print(cols)
