import time

from board import drop, just_won, open_columns, other, undo, WIDTH, HEIGHT

TIE_ORDER = [3, 2, 4, 1, 5, 0, 6]


class _OutOfTime(Exception):
    pass


def _score_column(board, col, me, to_move, plies, deadline):
    """Score for `me` of dropping `to_move` into `col`, looking `plies` discs ahead (this one included)."""
    if deadline is not None and time.monotonic() > deadline:
        raise _OutOfTime()
    drop(board, col, to_move)
    try:
        if just_won(board, col):
            return 1 if to_move == me else -1
        if plies <= 1 or not open_columns(board):
            return 0
        return _best(board, me, other(to_move), plies - 1, deadline)
    finally:
        undo(board, col)


def _best(board, me, to_move, plies, deadline):
    """Score for `me` when `to_move` plays next: `to_move` picks the column best for itself."""
    scores = [_score_column(board, col, me, to_move, plies, deadline) for col in open_columns(board)]
    if not scores:
        return 0
    return max(scores) if to_move == me else min(scores)


def _round(board, me, plies, deadline=None):
    """Maps each open column to its score for `me`, looking `plies` discs ahead."""
    return {col: _score_column(board, col, me, me, plies, deadline) for col in open_columns(board)}


def _pick(scores):
    """The best-scoring column. Ties go to the column nearest the middle."""
    # max() returns the first best column it meets, so walking TIE_ORDER breaks ties toward the middle.
    return max((col for col in TIE_ORDER if col in scores), key=lambda col: scores[col])


def _ordered_columns(board):
    """Open columns, from the middle outwards."""
    return [col for col in TIE_ORDER if len(board[col]) < HEIGHT]


def _pruned_score(board, col, me, to_move, plies, deadline, alpha, beta):
    """Alpha-beta version of _score_column. alpha/beta are bounds for `me`, from its point of view."""
    if deadline is not None and time.monotonic() > deadline:
        raise _OutOfTime()
    drop(board, col, to_move)
    try:
        if just_won(board, col):
            return 1 if to_move == me else -1
        if plies <= 1 or not open_columns(board):
            return 0
        return _pruned_best(board, me, other(to_move), plies - 1, deadline, alpha, beta)
    finally:
        undo(board, col)


def _pruned_best(board, me, to_move, plies, deadline, alpha, beta):
    for col in _ordered_columns(board):
        value = _pruned_score(board, col, me, to_move, plies, deadline, alpha, beta)
        if to_move == me:
            alpha = max(alpha, value)
            if alpha >= beta:
                break  # a win for me: nothing beats it
        else:
            beta = min(beta, value)
            if beta <= alpha:
                break  # this reply is no better for me than my best column so far: give up
    return alpha if to_move == me else beta


def _pruned_round(board, me, plies, deadline=None):
    """Maps each column searched to its score for `me`. A column given up on holds a bound: at most the
    best score found before it. Stops early at a win. The board is unchanged afterwards."""
    scores = {}
    alpha, beta = -1, 1
    for col in _ordered_columns(board):
        value = _pruned_score(board, col, me, me, plies, deadline, alpha, beta)
        scores[col] = value
        alpha = max(alpha, value)
        if alpha >= beta:
            break
    return scores


def simple_best_move(board, me, depth=3):
    """Fixed-depth version: looks `depth` discs ahead. The board is unchanged afterwards."""
    scores = _round(board, me, depth)
    if not scores:
        return None
    return _pick(scores)


def find_best_move(board, me, seconds=1.8):
    """The column that `me` ("R" or "Y") should play. The board has to be unchanged afterwards.

    Searches one disc ahead, then two, then three, and so on, until the board is full or time runs out.
    A round that finds a forced win ends the search with that win. A round where every column loses
    plays the column from the round before. A round cut off by the clock is thrown away.
    """
    deadline = time.monotonic() + seconds
    empty = WIDTH * HEIGHT - sum(len(column) for column in board)
    last_choice = None
    for plies in range(1, empty + 1):
        try:
            scores = _pruned_round(board, me, plies, deadline)
        except _OutOfTime:
            break
        choice = _pick(scores)
        if scores[choice] == 1:
            return choice
        if all(score == -1 for score in scores.values()) and last_choice is not None:
            return last_choice
        last_choice = choice
    if last_choice is None and empty > 0:
        # Not even one round finished in time: play the most central open column.
        last_choice = next(col for col in TIE_ORDER if len(board[col]) < HEIGHT)
    return last_choice
