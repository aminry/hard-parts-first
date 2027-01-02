def _score_cells(size, ship_sizes, state, active_hits):
    """Score each UNKNOWN cell by how many valid ship placements cover it."""
    scores = [[0] * size for _ in range(size)]
    targeting = bool(active_hits)

    for length in ship_sizes:
        dirs = ((0, 1),) if length == 1 else ((0, 1), (1, 0))
        for dr, dc in dirs:
            max_r = size - (length - 1) * dr
            max_c = size - (length - 1) * dc
            for r in range(max_r):
                for c in range(max_c):
                    hits_in_window = 0
                    valid = True
                    for i in range(length):
                        nr, nc = r + i * dr, c + i * dc
                        st = state[nr][nc]
                        if st == "MISS" or st == "SUNK":
                            valid = False
                            break
                        if (nr, nc) in active_hits:
                            hits_in_window += 1
                    if not valid or (targeting and hits_in_window == 0):
                        continue
                    weight = hits_in_window if targeting else 1
                    for i in range(length):
                        nr, nc = r + i * dr, c + i * dc
                        if state[nr][nc] == "UNKNOWN":
                            scores[nr][nc] += weight

    return scores


def _best_unknown_cell(scores, state):
    best_cell = None
    best_score = -1
    for r, row in enumerate(state):
        for c, st in enumerate(row):
            if st == "UNKNOWN" and scores[r][c] > best_score:
                best_score = scores[r][c]
                best_cell = (r, c)
    return best_cell, best_score


def sink_all_ships(board):
    """Fire shots with board.check_shot(row, col) until every ship is sunk."""
    size = board.size
    ship_sizes = tuple(length for length in board.ship_sizes if length > 0)
    ships_left = len(ship_sizes)
    if ships_left == 0:
        return
    max_len = max(ship_sizes)
    state = [["UNKNOWN"] * size for _ in range(size)]
    active_hits = set()

    while ships_left > 0:
        scores = _score_cells(size, ship_sizes, state, active_hits)
        cell, best_score = _best_unknown_cell(scores, state)
        if active_hits and best_score == 0:
            active_hits.clear()
            scores = _score_cells(size, ship_sizes, state, active_hits)
            cell, _ = _best_unknown_cell(scores, state)

        r, c = cell
        result = board.check_shot(r, c)
        state[r][c] = result

        if result == "HIT":
            active_hits.add(cell)
        elif result == "SUNK":
            ships_left -= 1
            # Only drop active_hits on a contiguous H/V line with (r, c)
            # within max_len; unrelated hits must belong to live ships.
            possible = {(r, c)}
            for dr, dc in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                for step in range(1, max_len):
                    nr, nc = r + step * dr, c + step * dc
                    if (nr, nc) in active_hits:
                        possible.add((nr, nc))
                    else:
                        break
            active_hits -= possible
