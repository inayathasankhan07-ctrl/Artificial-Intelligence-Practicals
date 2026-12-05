# Tic-Tac-Toe using Minimax

board = [" "] * 9

def display():
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
        if i < 6:
            print("---------")

def winner():
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] != " ":
            return board[a]

    return None

def minimax(is_max):
    result = winner()

    if result == "O":
        return 1
    if result == "X":
        return -1
    if " " not in board:
        return 0

    if is_max:
        best = -float("inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                best = max(best, minimax(False))
                board[i] = " "

        return best

    else:
        best = float("inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                best = min(best, minimax(True))
                board[i] = " "

        return best

def computer_move():
    best_score = -float("inf")
    move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    if move is not None:
        board[move] = "O"

print("You are X. Computer is O.")

while True:
    display()

    if winner():
        print(winner(), "wins!")
        break

    if " " not in board:
        print("Draw!")
        break

    move = int(input("Enter position (1-9): ")) - 1

    if move < 0 or move >= 9 or board[move] != " ":
        print("Invalid move!")
        continue

    board[move] = "X"

    if winner():
        display()
        print("You win!")
        break

    if " " not in board:
        display()
        print("Draw!")
        break

    computer_move()

    if winner():
        display()
        print("Computer wins!")
        break

    if " " not in board:
        display()
        print("Draw!")
        break