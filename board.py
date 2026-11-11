def create_board():

    pieces = ["R","N","B","Q","K","B","N","R"]
    board = [[None for col in range(8)]for row in range(8)]

    for col in range(8):
        board[0][col]="b"+pieces[col]
        board[1][col]="bP"
        board[6][col]="wP"
        board[7][col]="w"+pieces[col]

    return board

if __name__ == "__main__":
    board = create_board()
    for row in board:
        print(row)