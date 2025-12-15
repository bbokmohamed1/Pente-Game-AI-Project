from pente_board import PenteBoard


class PenteAI:
    def __init__(self, max_depth=2):
        self.max_depth = max_depth
        self.cache = {}

    # ================== Evaluation ==================
    def evaluate_board(self, board, player):
        opp = board.get_opponent(player)

        if board.check_win(player):
            return 10_000_000
        if board.check_win(opp):
            return -10_000_000

        return self._eval_side(board, player) - self._eval_side(board, opp)

    def _eval_side(self, board, player):
        score = board.captures[player] * 800
        dirs = [(1,0),(0,1),(1,1),(1,-1)]
        n = board.size
        b = board.board

        for r in range(n):
            for c in range(n):
                if b[r][c] != player:
                    continue
                for dr, dc in dirs:
                    pr, pc = r-dr, c-dc
                    if 0 <= pr < n and 0 <= pc < n and b[pr][pc] == player:
                        continue

                    length = 0
                    rr, cc = r, c
                    while 0 <= rr < n and 0 <= cc < n and b[rr][cc] == player:
                        length += 1
                        rr += dr
                        cc += dc

                    score += length * length * 10

        return score

    # ================== Minimax + AlphaBeta + Cache ==================
    def minimax(self, board, depth, alpha, beta, maxing, player):
        opp = board.get_opponent(player)

        key = (
            tuple(map(tuple, board.board)),
            board.captures[player],
            board.captures[opp],
            depth,
            maxing
        )

        if key in self.cache:
            return self.cache[key]

        if depth == 0 or board.check_win(player) or board.check_win(opp):
            val = self.evaluate_board(board, player)
            self.cache[key] = val
            return val

        moves = board.get_advanced_moves()

        if maxing:
            best = -1e18
            for r, c in moves:
                nb = board.copy()
                nb.place_stone(r, c, player)
                val = self.minimax(nb, depth-1, alpha, beta, False, player)
                best = max(best, val)
                alpha = max(alpha, val)
                if beta <= alpha:
                    break
        else:
            best = 1e18
            for r, c in moves:
                nb = board.copy()
                nb.place_stone(r, c, opp)
                val = self.minimax(nb, depth-1, alpha, beta, True, player)
                best = min(best, val)
                beta = min(beta, val)
                if beta <= alpha:
                    break

        self.cache[key] = best
        return best

    # ================== Best Move ==================
    def get_best_move(self, board, player):
        self.cache.clear()

        best_score = -1e18
        best_move = None

        for r, c in board.get_advanced_moves():
            nb = board.copy()
            nb.place_stone(r, c, player)
            score = self.minimax(
                nb,
                self.max_depth,
                -1e18,
                1e18,
                False,
                player
            )
            if score > best_score:
                best_score = score
                best_move = (r, c)

        return best_move
