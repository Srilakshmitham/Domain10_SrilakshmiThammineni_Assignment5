def is_valid_sudoku(board):
    seen = set()

    for i in range(9):
        for j in range(9):
            num = board[i][j]
            if num == '.' or num == 0:
                continue
            

            
            row_key = f"row{i}-{num}"
            col_key = f"col{j}-{num}"
            box_key = f"box{i//3}-{j//3}-{num}"

            
            if row_key in seen or col_key in seen or box_key in seen:
                return False

            
            seen.update([row_key, col_key, box_key])

    return True
