import unittest
from tictactoe.game import Game
from tictactoe.ai import find_best_move


class TestTicTacToe(unittest.TestCase):
    def test_win_detection(self):
        g = Game()
        g.board = ["X", "X", "X", " ", " ", " ", " ", " ", " "]
        self.assertTrue(g.current_winner("X"))

    def test_minimax_choose_win(self):
        # AI is O, it can win by placing at index 2
        board = ["O", "O", " ", "X", "X", " ", " ", " ", " "]
        pos = find_best_move(board, ai_player="O")
        self.assertEqual(pos, 2)

    def test_minimax_block_opponent(self):
        # AI should block X at index 2
        board = ["X", "X", " ", "O", " ", " ", " ", " ", " "]
        pos = find_best_move(board, ai_player="O")
        self.assertEqual(pos, 2)


if __name__ == "__main__":
    unittest.main()

