"""A board is a list of 7 columns. Each column is a list of "R" and "Y", bottom disc first, 6 at most."""
WIDTH, HEIGHT = 7, 6


def parse(text):
    """Builds a board from rows of text, top row first, with "." for an empty cell. Empty top rows can be left out."""
    rows = [line.split() for line in text.strip().splitlines()]
    return [[row[col] for row in reversed(rows) if row[col] != "."] for col in range(WIDTH)]


def other(player):
    return "Y" if player == "R" else "R"


def open_columns(board):
    return [col for col in range(WIDTH) if len(board[col]) < HEIGHT]


def drop(board, col, player):
    board[col].append(player)


def undo(board, col):
    board[col].pop()


def just_won(board, col):
    """Did the top disc in this column complete four in a row?"""
    row = len(board[col]) - 1
    player = board[col][row]
    for dc, dr in ((1, 0), (0, 1), (1, 1), (1, -1)):
        run = 1
        for sign in (1, -1):
            c, r = col + sign * dc, row + sign * dr
            while 0 <= c < WIDTH and 0 <= r < len(board[c]) and board[c][r] == player:
                run += 1
                c, r = c + sign * dc, r + sign * dr
        if run >= 4:
            return True
    return False
