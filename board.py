def create_board():

    pieces = ["R","N","B","Q","K","B","N","R"]
    board = [[None for col in range(8)]for row in range(8)]

    for col in range(8):
        board[0][col]="b"+pieces[col]
        board[1][col]="bP"
        board[6][col]="wP"
        board[7][col]="w"+pieces[col]

    return board

def piece_moves(board,row,col):
    available = []
    if board[row][col] is not None and board[row][col][1] == "P":
        if board[row][col][0] == "w":
            direction = -1
            enemy = "b"
            start_row = 6
        else:
            direction = 1
            enemy = "w"
            start_row = 1
        if is_in_bounds(row+direction,col) and board[row+direction][col] is None:
            available.append((row+direction,col))
            if row == start_row:
                if  is_in_bounds(row+direction*2,col) and board[row+direction*2][col] is None:
                    available.append((row+direction*2,col))
        if is_in_bounds(row+direction,col-1) and board[row+direction][col-1] is not None and board[row+direction][col-1][0] == enemy:
                    available.append((row+direction,col-1))
        if is_in_bounds(row+direction,col+1) and board[row+direction][col+1] is not None and board[row+direction][col+1][0] == enemy:
                    available.append((row+direction,col+1))

    return available
        
def is_in_bounds(row,col):
    return 0<=row<8 and 0<=col<8

if __name__ == "__main__":
    board = create_board()
    for row in board:
        print(row)