import time

from board import HEIGHT, WIDTH, drop, just_won, other, undo

CENTER_ORDER = (3, 2, 4, 1, 5, 0, 6)
TIME_LIMIT = 1.9


class _Timeout(Exception):
    pass


def _ordered_columns(board):
    return [col for col in CENTER_ORDER if len(board[col]) < HEIGHT]


def _negamax(board, player, depth, empty, alpha, beta, deadline):
    if time.monotonic() >= deadline:
        raise _Timeout

    cols = _ordered_columns(board)
    if depth == 0 or not cols:
        return 0

    # 1. If we can win right now, take it (larger `empty` means sooner win).
    for col in cols:
        drop(board, col, player)
        won = just_won(board, col)
        undo(board, col)
        if won:
            return empty

    if depth == 1:
        return 0

    # 2. If the opponent has immediate winning moves, we must block (or we lose next turn).
    opp = other(player)
    threats = []
    for col in cols:
        drop(board, col, opp)
        opp_won = just_won(board, col)
        undo(board, col)
        if opp_won:
            threats.append(col)
            if len(threats) == 2:
                return -(empty - 1)

    if threats:
        cols = threats

    # 3. Search remaining moves with alpha-beta pruning.
    best = -empty
    for col in cols:
        drop(board, col, player)
        try:
            score = -_negamax(board, opp, depth - 1, empty - 1, -beta, -alpha, deadline)
        finally:
            undo(board, col)
        if score > best:
            best = score
        if score > alpha:
            alpha = score
            if alpha >= beta:
                break
    return best


def _search_root(board, me, depth, empty, deadline, cols):
    opp = other(me)
    best_col = cols[0]
    best_score = -empty - 1
    alpha = -empty - 1
    beta = empty + 1

    for col in cols:
        drop(board, col, me)
        try:
            score = -_negamax(board, opp, depth - 1, empty - 1, -beta, -alpha, deadline)
        finally:
            undo(board, col)
        if score > best_score:
            best_score = score
            best_col = col
        if score > alpha:
            alpha = score
    return best_col, best_score


def find_best_move(board, me):
    """Return the column (0 to 6) that `me` ("R" or "Y") should play. Leaves `board` unchanged."""
    cols = _ordered_columns(board)
    for col in cols:
        drop(board, col, me)
        won = just_won(board, col)
        undo(board, col)
        if won:
            return col

    opp = other(me)
    threats = []
    for col in cols:
        drop(board, col, opp)
        opp_won = just_won(board, col)
        undo(board, col)
        if opp_won:
            threats.append(col)
            if len(threats) == 2:
                return threats[0]
    if threats:
        return threats[0]

    deadline = time.monotonic() + TIME_LIMIT
    empty = WIDTH * HEIGHT - sum(len(col) for col in board)
    best_col = cols[0]

    for depth in range(1, empty + 1):
        try:
            col, score = _search_root(board, me, depth, empty, deadline, cols)
        except _Timeout:
            break
        best_col = col
        if score != 0:
            # First depth with a forced win or forced loss gives the soonest outcome.
            break

    return best_col
