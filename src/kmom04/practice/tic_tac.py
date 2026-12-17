def create_board():
    """
    board
    Create a 3x3 grid, representing a tic-tac-toe game, initialized with spaces
    Returns:
        list: Game board.
    """
    board = []
    for _i in range(3):
        row = []
        for _j in range(3):
            row.append(" ")
        board.append(row)
    return board

def print_board(board):
    """
    Print current game board.

    Arguments:
        board (list): Game board.
    """

    for row in board:
        print(" | ".join(row))
        print("---------")


def check_winner(board, player):
    """
    Check if a player has won.
    A player wins if their symbol has been placed three times in a row.
    A player can win horizontally, vertically and diagonally.

    Arguments:
        board (list): Game board.
        player (str): Player symbol.
    Returns:
        bool: If player has won.
    """

    for row in board:
        if row [0] == player and row[1] == player and row[2] == player:
            return True
        if board [0][0] == player and board[1][0] == player and board [2][0] == player:
            return True
        if board [0][0] == player and board[1][1] == player and board [2][2] == player:
            return True
        if board [0][1] == player and board[1][1] == player and board [2][1] == player:
            return True
        if board [0][2] == player and board[1][2] == player and board [2][2] == player:
             return True
        if board [0][2] == player and board[1][1] == player and board [2][0] == player:
            return True
    return False
        






def is_full(board):
    """
    Return True if the board is full. Otherwise False.

    Arguments:
        board (list): Game board.

    Returns:
        bool: If board is full.
    """

    for row in board:
        for cell in row:
            if cell == " ":
                return False

    return True





def tic_tac_toe():
    board = create_board()
    current_player = "X"
    game_over = False
    while not game_over:
        print_board(board)
        try:
            row = int(input(f"Player {current_player}, enter row (0-2): "))
            col = int(input(f"Player {current_player}, enter col (0-2): "))

            if not (0 <= row <= 2 and 0 <= col <= 2):
                print("Coordinates out of range.")
                #continue

            elif board[row][col] != " ":
                print("Cell already taken. Choose another.")
                #continue
            else:
                board[row][col] = current_player

                if check_winner(board, current_player):
                    print_board(board)
                    print(f"Player {current_player} wins!")
                    game_over = True
                elif is_full(board):
                    print_board(board)
                    print("It's a tie!")
                    game_over = True

                if current_player == "O":
                    current_player = "X"
                else:
                    current_player = "O"
        except ValueError:
            print("Invalid input. Enter numbers 0-2.")

if __name__ == "__main__":
    tic_tac_toe()