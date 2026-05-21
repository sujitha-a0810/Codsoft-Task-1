import math
def print_board(board):
    print("\n")
    for row in board:
        print(" | ".join(row))
        print("-" * 9)
def is_moves_left(board):
    for row in board:
        if '-' in row:
            return True
    return False
def evaluate(board):
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2] and board[row][0] != '-':
            return 10 if board[row][0] == 'O' else -10
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != '-':
            return 10 if board[0][col] == 'O' else -10
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != '-':
        return 10 if board[0][0] == 'O' else -10
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != '-':
        return 10 if board[0][2] == 'O' else -10
    return 0
def minimax(board, depth, is_max):
    score = evaluate(board)
    if score == 10:
        return score - depth
    if score == -10:
        return score + depth
    if not is_moves_left(board):
        return 0
    if is_max:
        best = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == '-':
                    board[i][j] = 'O'
                    best = max(best, minimax(board, depth + 1, False))
                    board[i][j] = '-'
        return best
    else:
        best = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == '-':
                     board[i][j] = 'X'
                     best = min(best, minimax(board, depth + 1, True))
                     board[i][j] = '-'
        return best
def find_best_move(board):
    best_val = -math.inf
    best_move = (-1, -1)
    for i in range(3):
        for j in range(3):
            if board[i][j] == '-':
                board[i][j] ='O'
                move_val = minimax(board, 0, False)
                board[i][j] = '-'
                if move_val > best_val:
                    best_move = (i, j)
                    best_val = move_val
    return best_move
def play_game():
    board = [['-' for _ in range(3)] for _ in range(3)]  
    print("      TIC-TAC-TOE AI (UNBEATABLE)       ")       
    print("You are 'X' | AI is 'O'")
    print_board(board)  
    while is_moves_left(board) and evaluate(board) == 0:
        try:
            row, col = map(int, input("Enter row and col (0, 1, or 2) separated by space: ").split())
            if board[row][col] != '-':
                print("This position is already taken! Try again.")
                continue
            board[row][col] = 'X'
        except (ValueError, IndexError):
            print("Invalid input! Please enter numbers 0, 1, or 2 only.")
            continue
        print_board(board)
        if evaluate(board) == -10 or not is_moves_left(board):
            break
        print("AI is thinking its move...")
        ai_row, ai_col = find_best_move(board)
        board[ai_row][ai_col] = 'O'
        print_board(board)
    final_score = evaluate(board)
    if final_score == 10:
        print("AI/Chatbot Won! As expected, unbeatable! 😎")
    elif final_score == -10:
        print("Wow! You beat the AI! Brilliant game! 🎉")
    else:
        print("It's a Draw! Well played! 🤝")
if __name__ == "__main__":
    play_game()                                                        
