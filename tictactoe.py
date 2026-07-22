# Tic-Tac-Toe Game
# Two players: X and O
# Type 'q' to quit the game

def tic_tac_toe():
    board = [" " for _ in range(9)]

    current_player = "X"

    def display_board():
        print("\n")
        print(f" {board[0]} | {board[1]} | {board[2]} ")
        print("---+---+---")
        print(f" {board[3]} | {board[4]} | {board[5]} ")
        print("---+---+---")
        print(f" {board[6]} | {board[7]} | {board[8]} ")
        print("\n")

    def check_winner():
        winning_positions = [
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            (0, 4, 8),
            (2, 4, 6)
        ]

        for a, b, c in winning_positions:
            if board[a] == board[b] == board[c] != " ":
                return board[a]

        return None

    def check_draw():
        return " " not in board

    print("===== TIC-TAC-TOE GAME =====")
    print("Enter a number from 1 to 9")
    print("Type 'q' to quit")

    while True:
        display_board()

        print(f"Player {current_player}'s turn")
        user_input = input("Enter position: ")

        if user_input.lower() == "q":
            print("Game exited. Thank you for playing!")
            break

        if not user_input.isdigit():
            print("Invalid input! Enter a number from 1 to 9.")
            continue

        position = int(user_input)

        if position < 1 or position > 9:
            print("Please enter a number between 1 and 9.")
            continue

        index = position - 1

        if board[index] != " ":
            print("This position is already taken!")
            continue

        board[index] = current_player

        # Show current game state after every move
        display_board()

        winner = check_winner()

        if winner:
            print(f"🎉 Congratulations! Winner is '{winner}' 🏆")
            break

        if check_draw():
            print("🤝 Game Draw!")
            break

        # Change player
        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"


# Start the game
tic_tac_toe()