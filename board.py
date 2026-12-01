import copy

VALUES = {"P":1,"N":3,"B":3,"R":5,"Q":9,"K":0}

ROOK_DIRECTIONS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
BISHOP_DIRECTIONS = [(1, 1), (-1, 1), (1, -1), (-1, -1)]
QUEEN_DIRECTIONS = ROOK_DIRECTIONS + BISHOP_DIRECTIONS
KNIGHT_OFFSETS = [(2, 1), (1, 2), (-2, 1), (2, -1), (1, -2), (-1, 2), (-2, -1), (-1, -2)]
KING_OFFSETS = QUEEN_DIRECTIONS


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
    piece = board[row][col]
    if piece is not None:
        if piece[0] == "w":
            enemy = "b"
        else:
            enemy = "w"
        if piece[1] == "P":
            available  = pawn_moves(board,row,col,enemy)
        elif piece[1]=="R":
            available = slide_moves(board,row,col,enemy,ROOK_DIRECTIONS)
        elif piece[1]=="B":
            available = slide_moves(board,row,col,enemy,BISHOP_DIRECTIONS)
        elif piece[1]=="Q":
            available = slide_moves(board,row,col,enemy,QUEEN_DIRECTIONS)
        elif piece[1]=="N":
            available = step_moves(board,row,col,enemy,KNIGHT_OFFSETS)
        elif piece[1]=="K":
            available = step_moves(board,row,col,enemy,KING_OFFSETS)
    return available
        
def is_in_bounds(row,col):
    return 0<=row<8 and 0<=col<8

def pawn_moves(board,row,col,enemy):
    available = []
    if board[row][col][0] == "w":
        direction = -1
        start_row = 6
    else:
        direction = 1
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

def slide_moves(board,row,col,enemy,directions):
    available = []
    for dr,dc in directions:
        for i in range(1,8):
            if is_in_bounds(row+dr*i,col+dc*i):
                if board[row+dr*i][col+dc*i] is None:
                    available.append((row+dr*i,col+dc*i))
                elif board[row+dr*i][col+dc*i][0] == enemy:
                    available.append((row+dr*i,col+dc*i))
                    break
                else:
                    break
    return available

def step_moves(board,row,col,enemy,directions):
    available = []
    for dr,dc in directions:
        if dr==dc==0:
            continue
        available += is_available(board,row+dr,col+dc,enemy)
    
    return available

def is_available(board,row,col,enemy):
    available = []
    if is_in_bounds(row,col):
        if board[row][col] is None:
            available.append((row,col))
        elif board[row][col][0] == enemy:
            available.append((row,col))
    return available

def find_king(board,color):
    for row in range(8):
        for col in range(8):
            if board[row][col] is not None:
                if board[row][col][0]==color and board[row][col][1]=="K":
                    return (row,col)

def is_in_check(board,color):
    moves = []
    king_pos = find_king(board,color)
    for row in range(8):
        for col in range(8):
            if board[row][col]is not None:
                if board[row][col][0]!=color:
                    moves += piece_moves(board,row,col)
                    if king_pos in moves:
                        return True
    return False

def legal_moves(board,row,col):
    leg_moves = []
    moves = piece_moves(board,row,col)
    color = board[row][col][0]
    for move in moves:
        new_board=copy.deepcopy(board)
        new_board[move[0]][move[1]] = new_board[row][col]
        new_board[row][col] = None
        if not is_in_check(new_board,color):
            leg_moves.append(move)
    return leg_moves

def has_legal_moves(board,color):
    for row in range(8):
        for col in range(8):
            if board[row][col] is not None and board[row][col][0]==color:
                if legal_moves(board,row,col):
                    return True
    return False

def game_status(board,color):
    if has_legal_moves(board,color):
        return "Playing"
    if is_in_check(board,color):
        return "Checkmate"
    return "Stalemate"

def all_legal_moves(board,color):
    result = []
    for row in range(8):
        for col in range(8):
            if board[row][col] is not None and board[row][col][0]==color:
                for move in legal_moves(board,row,col):
                    result.append(((row,col),move))
    return result

def make_move(board,start,end):
    start_row,start_col=start
    end_row,end_col=end
    board[end_row][end_col] = board[start_row][start_col]
    board[start_row][start_col] = None
    if board[end_row][end_col][1]=="P" and (end_row == 7 or end_row==0):
        board[end_row][end_col] = board[end_row][end_col][0] + "Q"

def evaluate_board(board):
    total =0
    for row in range(8):
        for col in range(8):
            if board[row][col]is not None:
                val = VALUES[board[row][col][1]]
                if board[row][col][0]=="w":
                    total+= val
                else:
                    total -= val
    return total

def best_move(board,depth,color):
    if color=="b":
        opponent = "w"
        sign =-1
    else:
        opponent = "b"
        sign =1
    bestmove =None
    moves = all_legal_moves(board,color)
    bestscore = float("-inf")
    for start,end in moves:
        copy_board = copy.deepcopy(board)
        make_move(copy_board,start,end)
        score = minimax(copy_board,depth-1,opponent,float("-inf"),float("inf"))
        if score*sign> bestscore:
            bestscore =score*sign
            bestmove = (start,end)
    return bestmove

def minimax(board,depth,color,alpha,beta):
    
    if depth==0:
        return evaluate_board(board)
        
    if color =="w":
        best = float("-inf")
        moves = all_legal_moves(board,color)
        if not moves:
            status = game_status(board,color)
            if status == "Checkmate":
                return -1000
            elif status == "Stalemate":
                return 0
        for start,end in moves:
            copy_board = copy.deepcopy(board)
            make_move(copy_board,start,end)
            score = minimax(copy_board,depth-1,"b",alpha,beta)
            best = max(best,score)
            alpha = max(alpha,best)
            if(beta<=alpha):
                break
    else:
        best = float("inf")
        moves = all_legal_moves(board,color)
        if not moves:
            status = game_status(board,color)
            if status == "Checkmate":
                return 1000
            elif status == "Stalemate":
                return 0
        for start,end in moves:
            copy_board = copy.deepcopy(board)
            make_move(copy_board,start,end)
            score = minimax(copy_board,depth-1,"w",alpha,beta)
            best = min(best,score)
            beta = min(beta,best)
            if(beta<=alpha):
                break
    return best
        

if __name__ == "__main__":
    board = create_board()
    for row in board:
        print(row)