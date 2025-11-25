def print_board(board):
    print("\n")
    symbols = {"X": "❌", "O": "⭕", " ": "   "}
    for i in range(3):
        print(f" {symbols[board[i][0]]} | {symbols[board[i][1]]} | {symbols[board[i][2]]} ")
        if i < 2:
            print("-----------")
    print("\n")

def check_winner(board, player):
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True
    return False

def is_board_full(board):
    return all(board[i][j] != " " for i in range(3) for j in range(3))

def print_position_guide():
    print("\n📍 Position Guide:")
    print(" 1 | 2 | 3 ")
    print("-----------")
    print(" 4 | 5 | 6 ")
    print("-----------")
    print(" 7 | 8 | 9 \n")

def tic_tac_toe():
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "X"
    
    print("🎮 Welcome to Tic Tac Toe!")
    print_position_guide()
    
    while True:
        print_board(board)
        
        while True:
            try:
                pos = int(input(f"Player {current_player}, enter position (1-9): ")) - 1
                row, col = pos // 3, pos % 3
                
                if pos < 0 or pos > 8 or board[row][col] != " ":
                    print("❌ Invalid move! Try again.")
                    continue
                break
            except ValueError:
                print("⚠️ Enter a number between 1 and 9.")
        
        board[row][col] = current_player
        
        if check_winner(board, current_player):
            print_board(board)
            print(f"🏆 Player {current_player} wins!")
            break
        
        if is_board_full(board):
            print_board(board)
            print("🤝 It's a draw!")
            break
        
        current_player = "O" if current_player == "X" else "X"

if __name__ == "__main__":
    tic_tac_toe()