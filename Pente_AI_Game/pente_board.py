class PenteBoard:
    EMPTY = 0
    WHITE = 1
    BLACK = 2

    def __init__(self, size=19):
        self.size = size
        self.board = [[self.EMPTY for _ in range(size)] for _ in range(size)]
        self.captures = {self.WHITE: 0, self.BLACK: 0}

    def in_bounds(self, row, col):
        return 0 <= row < self.size and 0 <= col < self.size

    def get_opponent(self, player):
        return self.BLACK if player == self.WHITE else self.WHITE

    def place_stone(self, row, col, player):
        if not self.in_bounds(row, col):
            raise ValueError("Out of bounds")
        if self.board[row][col] != self.EMPTY:
            raise ValueError("Cell not empty")

        self.board[row][col] = player
        captured = self.apply_captures(row, col, player)
        self.captures[player] += len(captured) // 2
        return captured

    def apply_captures(self, row, col, player):
        opponent = self.get_opponent(player)
        captured = []
        dirs = [(1,0),(0,1),(1,1),(1,-1)]

        for dr, dc in dirs:
            for sign in [1, -1]:
                r1 = row + dr*sign
                c1 = col + dc*sign
                r2 = row + dr*2*sign
                c2 = col + dc*2*sign
                r3 = row + dr*3*sign
                c3 = col + dc*3*sign

                if self.in_bounds(r3,c3):
                    if (self.board[r1][c1] == opponent and
                        self.board[r2][c2] == opponent and
                        self.board[r3][c3] == player):
                        captured.extend([(r1,c1),(r2,c2)])

        for r,c in captured:
            self.board[r][c] = self.EMPTY

        return captured

    def check_five_in_a_row(self, player):
        dirs = [(1,0),(0,1),(1,1),(1,-1)]
        for r in range(self.size):
            for c in range(self.size):
                if self.board[r][c] != player:
                    continue
                for dr, dc in dirs:
                    count = 1
                    nr, nc = r+dr, c+dc
                    while self.in_bounds(nr,nc) and self.board[nr][nc]==player:
                        count += 1
                        if count == 5:
                            return True
                        nr += dr
                        nc += dc
        return False

    def check_win(self, player):
        return self.captures[player] >= 5 or self.check_five_in_a_row(player)

    def get_legal_moves(self):
        return [(r,c) for r in range(self.size)
                      for c in range(self.size)
                      if self.board[r][c] == self.EMPTY]

    def get_advanced_moves(self, radius=2):
        moves = set()
        for r in range(self.size):
            for c in range(self.size):
                if self.board[r][c] != self.EMPTY:
                    for dr in range(-radius, radius+1):
                        for dc in range(-radius, radius+1):
                            nr, nc = r+dr, c+dc
                            if self.in_bounds(nr,nc) and self.board[nr][nc]==self.EMPTY:
                                moves.add((nr,nc))
        return list(moves) if moves else self.get_legal_moves()

    def copy(self):
        b = PenteBoard(self.size)
        b.board = [row[:] for row in self.board]
        b.captures = self.captures.copy()
        return b
