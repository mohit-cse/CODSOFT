from typing import List, Optional

class Game:
    def __init__(self) -> None:
        self.board: List[str] = [" "] * 9

    def reset(self) -> None:
        self.board = [" "] * 9

    def make_move(self, idx: int, letter: str) -> bool:
        if 0 <= idx < 9 and self.board[idx] == " ":
            self.board[idx] = letter
            return True
        return False

    def available_moves(self) -> List[int]:
        return [i for i, v in enumerate(self.board) if v == " "]

    def is_draw(self) -> bool:
        return all(v != " " for v in self.board) and not (self.current_winner("X") or self.current_winner("O"))

    def current_winner(self, letter: str) -> bool:
        b = self.board
        # rows
        for row in range(3):
            if b[row * 3] == b[row * 3 + 1] == b[row * 3 + 2] == letter:
                return True
        # cols
        for col in range(3):
            if b[col] == b[col + 3] == b[col + 6] == letter:
                return True
        # diagonals
        if b[0] == b[4] == b[8] == letter:
            return True
        if b[2] == b[4] == b[6] == letter:
            return True
        return False

    def __str__(self) -> str:
        rows = []
        for r in range(3):
            rows.append(" | ".join(self.board[r*3:(r+1)*3]))
        return "\n---------\n".join(rows)
