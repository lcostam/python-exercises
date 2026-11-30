from collections import defaultdict

board = [
    ["1","2",".",".","3",".",".",".","."],
    ["4",".",".","5",".",".",".",".","."],
    [".","9","8",".",".",".",".",".","3"],
    ["5",".",".",".","6",".",".",".","4"],
    [".",".",".","8",".","3",".",".","5"],
    ["7",".",".",".","2",".",".",".","6"],
    [".",".",".",".",".",".","2",".","."],
    [".",".",".","4","1","9",".",".","8"],
    [".",".",".",".","8",".",".","7","9"]
]

def isValidSudoku(board):
    rows = defaultdict(set)
    cols = defaultdict(set)
    boxes = defaultdict(set)

    for r in range(9):
        for c in range(9):
            value = board[r][c]
            if value == ".":
                continue                      

            box = (r // 3, c // 3)           
            if value in rows[r] or value in cols[c] or value in boxes[box]:
                return False                

            rows[r].add(value)                
            cols[c].add(value)
            boxes[box].add(value)

    return True   
            
    
print(isValidSudoku(board))