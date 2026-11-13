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
    if board[row][col] is not None:
        if board[row][col][1] == "P":
            available  = pawn_moves(board,row,col)
        elif board[row][col][1]=="R":
            available = rook_moves(board,row,col)
        elif board[row][col][1]=="B":
            available = bishop_moves(board,row,col)
        elif board[row][col][1]=="Q":
            available = rook_moves(board,row,col)+bishop_moves(board,row,col)
        elif board[row][col][1]=="N":
            available = knight_moves(board,row,col)
        elif board[row][col][1]=="K":
            available = king_moves(board,row,col)
    return available
        
def is_in_bounds(row,col):
    return 0<=row<8 and 0<=col<8

def pawn_moves(board,row,col):
    available = []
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

def rook_moves(board,row,col):
    available = []
    if board[row][col][0] == "w":
        enemy = "b"
    else:
        enemy = "w"
    for i in range (1,8):
        if is_in_bounds(row+i,col):
            if board[row+i][col] is None:
                available.append((row+i,col))
            elif board[row+i][col][0] == enemy:
                available.append((row+i,col))
                break
            else:
                break
    for i in range(1,8):      
        if is_in_bounds(row-i,col):
            if board[row-i][col] is None:
                available.append((row-i,col))
            elif board[row-i][col][0] == enemy:
                available.append((row-i,col))
                break
            else:
                break
    for i in range(1,8):
        if is_in_bounds(row,col+i):
            if board[row][col+i] is None:
                available.append((row,col+i))
            elif board[row][col+i][0] == enemy:
                available.append((row,col+i))
                break
            else:
                break
    for i in range(1,8):
        if is_in_bounds(row,col-i):
            if board[row][col-i] is None:
                available.append((row,col-i))
            elif board[row][col-i][0]==enemy:
                available.append((row,col-i))
                break
            else:
                break
    return available

def bishop_moves(board,row,col):
    available = []
    if board[row][col][0] == "w":
        enemy = "b"
    else:
        enemy = "w"
    for i in range(1,8):
        if is_in_bounds(row+i,col+i):
            if board[row+i][col+i] is None:
                available.append((row+i,col+i))
            elif board[row+i][col+i][0]==enemy:
                available.append((row+i,col+i))
                break
            else:
                break
    for i in range(1,8):
        if is_in_bounds(row-i,col+i):
            if board[row-i][col+i] is None:
                available.append((row-i,col+i))
            elif board[row-i][col+i][0]==enemy:
                available.append((row-i,col+i))
                break
            else:
                break
    for i in range(1,8):
        if is_in_bounds(row+i,col-i):
            if board[row+i][col-i] is None:
                available.append((row+i,col-i))
            elif board[row+i][col-i][0]==enemy:
                available.append((row+i,col-i))
                break
            else:
                break
    for i in range(1,8):
        if is_in_bounds(row-i,col-i):
            if board[row-i][col-i] is None:
                available.append((row-i,col-i))
            elif board[row-i][col-i][0]==enemy:
                available.append((row-i,col-i))
                break
            else:
                break
    return available

def knight_moves(board,row,col):
    available = []
    if board[row][col][0] == "w":
        enemy = "b"
    else:
        enemy = "w"
    if is_in_bounds(row+2,col+1):
        if board[row+2][col+1] is None:
            available.append((row+2,col+1))
        elif board[row+2][col+1][0]==enemy:
            available.append((row+2,col+1))

    if is_in_bounds(row+1,col+2):
        if board[row+1][col+2] is None:
            available.append((row+1,col+2))
        elif board[row+1][col+2][0]==enemy:
            available.append((row+1,col+2))

    if is_in_bounds(row-2,col-1):
        if board[row-2][col-1] is None:
            available.append((row-2,col-1))
        elif board[row-2][col-1][0]==enemy:
            available.append((row-2,col-1))

    if is_in_bounds(row-1,col-2):
        if board[row-1][col-2] is None:
            available.append((row-1,col-2))
        elif board[row-1][col-2][0]==enemy:
            available.append((row-1,col-2))

    if is_in_bounds(row+1,col-2):
        if board[row+1][col-2] is None:
            available.append((row+1,col-2))
        elif board[row+1][col-2][0]==enemy:
            available.append((row+1,col-2))

    if is_in_bounds(row-1,col+2):
        if board[row-1][col+2] is None:
            available.append((row-1,col+2))
        elif board[row-1][col+2][0]==enemy:
            available.append((row-1,col+2))

    if is_in_bounds(row+2,col-1):
        if board[row+2][col-1] is None:
            available.append((row+2,col-1))
        elif board[row+2][col-1][0]==enemy:
            available.append((row+2,col-1))

    if is_in_bounds(row-2,col+1):
        if board[row-2][col+1] is None:
            available.append((row-2,col+1))
        elif board[row-2][col+1][0]==enemy:
            available.append((row-2,col+1))

    return available

def king_moves(board,row,col):
    available = []
    if board[row][col][0]=="w":
        enemy = "b"
    else:
        enemy = "w"
    if is_in_bounds(row+1,col):
        if board[row+1][col] is None:
            available.append((row+1,col))
        elif board[row+1][col][0] == enemy:
            available.append((row+1,col))

    if is_in_bounds(row+1,col+1):
        if board[row+1][col+1] is None:
            available.append((row+1,col+1))
        elif board[row+1][col+1][0] == enemy:
            available.append((row+1,col+1))

    if is_in_bounds(row+1,col-1):
        if board[row+1][col-1] is None:
            available.append((row+1,col-1))
        elif board[row+1][col-1][0] == enemy:
            available.append((row+1,col-1))

    if is_in_bounds(row,col+1):
        if board[row][col+1] is None:
            available.append((row,col+1))
        elif board[row][col+1][0] == enemy:
            available.append((row,col+1))

    if is_in_bounds(row,col-1):
        if board[row][col-1] is None:
            available.append((row,col-1))
        elif board[row][col-1][0] == enemy:
            available.append((row,col-1))

    if is_in_bounds(row-1,col):
        if board[row-1][col] is None:
            available.append((row-1,col))
        elif board[row-1][col][0] == enemy:
            available.append((row-1,col))

    if is_in_bounds(row-1,col+1):
        if board[row-1][col+1] is None:
            available.append((row-1,col+1))
        elif board[row-1][col+1][0] == enemy:
            available.append((row-1,col+1))

    if is_in_bounds(row-1,col-1):
        if board[row-1][col-1] is None:
            available.append((row-1,col-1))
        elif board[row-1][col-1][0] == enemy:
            available.append((row-1,col-1))

    return available

if __name__ == "__main__":
    board = create_board()
    for row in board:
        print(row)