def tic_tac_toe():
    board = [[' ']*3 for _ in range(3)]
    player = 'X'
    
    for _ in range(9):
        for row in board: print('|'.join(row))
        r, c = map(int, input(f"{player} (row col): ").split())
        if board[r][c] != ' ': continue
        board[r][c] = player
        
        if any(all(s == player for s in row) for row in board) or \
           any(all(board[r][c] == player for r in range(3)) for c in range(3)) or \
           all(board[i][i] == player for i in range(3)) or \
           all(board[i][2-i] == player for i in range(3)):
            print(f"{player} wins!")
            return
        player = 'O' if player == 'X' else 'X'
    print("Draw!")

tic_tac_toe()
