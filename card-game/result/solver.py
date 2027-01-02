"""Solver for the Card Game."""
from collections import defaultdict


class Solver:
    def __init__(self, game):
        self.game = game

    def find_triple(self):
        """Return three distinct grid positions whose values sum to self.game.target, or None."""
        grid = self.game.get_grid()
        items = list(grid.items())
        n = len(items)
        target = self.game.target
        for i in range(n):
            p1, v1 = items[i]
            need_pair = target - v1
            seen = {}
            for j in range(i + 1, n):
                p2, v2 = items[j]
                comp = need_pair - v2
                if comp in seen:
                    return (p1, seen[comp], p2)
                seen[v2] = p2
        return None

    def play(self):
        """Play valid moves until none remain, and return the number of turns played."""
        turns = 0
        while True:
            triple = self.find_triple()
            if triple is None:
                return turns
            self.game.play_move(*triple)
            turns += 1

    def _valid_value_triples(self, counts, target):
        """Return all valid value triples (a, b, c) with a <= b <= c summing to target."""
        vals = sorted(v for v, c in counts.items() if c > 0)
        val_set = set(vals)
        triples = []
        n = len(vals)
        for i in range(n):
            a = vals[i]
            for j in range(i, n):
                b = vals[j]
                c = target - a - b
                if c < b:
                    break
                if c not in val_set:
                    continue
                if a == b == c:
                    if counts[a] < 3:
                        continue
                elif a == b:
                    if counts[a] < 2:
                        continue
                elif b == c:
                    if counts[b] < 2:
                        continue
                triples.append((a, b, c))
        return triples

    def _pick_best_triple(self, counts, triples):
        """Pick the triple that leaves the fewest stranded cards, then most valid triples."""
        best_triple = None
        best_score = None
        for a, b, c in triples:
            counts[a] -= 1
            counts[b] -= 1
            counts[c] -= 1

            rem_count = 0
            active = set()
            for x, y, z in triples:
                if x == y == z:
                    ok = counts[x] >= 3
                elif x == y:
                    ok = counts[x] >= 2 and counts[z] >= 1
                elif y == z:
                    ok = counts[x] >= 1 and counts[y] >= 2
                else:
                    ok = counts[x] >= 1 and counts[y] >= 1 and counts[z] >= 1
                if ok:
                    rem_count += 1
                    active.add(x)
                    active.add(y)
                    active.add(z)
            stranded = sum(cnt for v, cnt in counts.items() if cnt > 0 and v not in active)
            score = (-stranded, rem_count)

            counts[a] += 1
            counts[b] += 1
            counts[c] += 1

            if best_score is None or score > best_score:
                best_score = score
                best_triple = (a, b, c)

        return best_triple

    def play_optimized(self):
        """Play to clear as many turns as possible, and return the number of turns played."""
        turns = 0
        target = self.game.target
        while True:
            grid = self.game.get_grid()
            positions = defaultdict(list)
            for pos, val in grid.items():
                positions[val].append(pos)
            counts = {val: len(pos_list) for val, pos_list in positions.items()}

            triples = self._valid_value_triples(counts, target)
            if not triples:
                return turns

            if len(triples) == 1:
                chosen = triples[0]
            else:
                chosen = self._pick_best_triple(counts, triples)

            p1, p2, p3 = (positions[v].pop() for v in chosen)
            self.game.play_move(p1, p2, p3)
            turns += 1
