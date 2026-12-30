import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "Games", "Tic-Tac-Toe"))

from solo import TicTacToeSolo, LINES


class TestTicTacToeSolo:
    def test_initial_board(self):
        game = TicTacToeSolo(123)
        assert game.board == [[" " for _ in range(3)] for _ in range(3)]
        assert game.player_id == 123

    def test_place_mark_valid(self):
        game = TicTacToeSolo(123)
        assert game.place_mark(0, 0, "X") is True
        assert game.board[0][0] == "X"

    def test_place_mark_out_of_bounds(self):
        game = TicTacToeSolo(123)
        assert game.place_mark(3, 0, "X") is False
        assert game.place_mark(0, 3, "X") is False
        assert game.place_mark(-1, 0, "X") is False

    def test_place_mark_occupied(self):
        game = TicTacToeSolo(123)
        game.place_mark(0, 0, "X")
        assert game.place_mark(0, 0, "O") is False
        assert game.board[0][0] == "X"

    def test_is_full_empty(self):
        game = TicTacToeSolo(123)
        assert game.is_full() is False

    def test_is_full_complete(self):
        game = TicTacToeSolo(123)
        for r in range(3):
            for c in range(3):
                game.place_mark(r, c, "X")
        assert game.is_full() is True

    def test_check_winner_row(self):
        game = TicTacToeSolo(123)
        game.place_mark(0, 0, "X")
        game.place_mark(0, 1, "X")
        game.place_mark(0, 2, "X")
        assert game.check_winner("X") is True
        assert game.check_winner("O") is False

    def test_check_winner_column(self):
        game = TicTacToeSolo(123)
        game.place_mark(0, 0, "X")
        game.place_mark(1, 0, "X")
        game.place_mark(2, 0, "X")
        assert game.check_winner("X") is True

    def test_check_winner_diagonal(self):
        game = TicTacToeSolo(123)
        game.place_mark(0, 0, "X")
        game.place_mark(1, 1, "X")
        game.place_mark(2, 2, "X")
        assert game.check_winner("X") is True

    def test_check_winner_anti_diagonal(self):
        game = TicTacToeSolo(123)
        game.place_mark(0, 2, "X")
        game.place_mark(1, 1, "X")
        game.place_mark(2, 0, "X")
        assert game.check_winner("X") is True

    def test_check_winner_no_winner(self):
        game = TicTacToeSolo(123)
        game.place_mark(0, 0, "X")
        game.place_mark(0, 1, "O")
        assert game.check_winner("X") is False
        assert game.check_winner("O") is False

    def test_reset_board(self):
        game = TicTacToeSolo(123)
        game.place_mark(0, 0, "X")
        game.reset_board()
        assert game.board == [[" " for _ in range(3)] for _ in range(3)]

    def test_bot_move_winning(self):
        game = TicTacToeSolo(123)
        game.place_mark(0, 0, "O")
        game.place_mark(0, 1, "O")
        game.bot_move()
        assert game.board[0][2] == "O"

    def test_bot_move_blocking(self):
        game = TicTacToeSolo(123)
        game.place_mark(0, 0, "X")
        game.place_mark(0, 1, "X")
        game.bot_move()
        assert game.board[0][2] == "O"

    def test_bot_move_center(self):
        game = TicTacToeSolo(123)
        game.bot_move()
        assert game.board[1][1] == "O"

    def test_bot_move_random(self):
        game = TicTacToeSolo(123)
        game.place_mark(1, 1, "X")
        move = game.bot_move()
        assert move is not None
        assert game.board[move[0]][move[1]] == "O"

    def test_bot_move_no_moves(self):
        game = TicTacToeSolo(123)
        for r in range(3):
            for c in range(3):
                game.place_mark(r, c, "X")
        assert game.bot_move() is None

    def test_render(self):
        game = TicTacToeSolo(123)
        game.place_mark(1, 1, "X")
        rendered = game.render()
        assert "```" in rendered
        assert "X" in rendered


class TestLines:
    def test_lines_coverage(self):
        # LINES should cover all 8 winning lines
        assert len(LINES) == 8
        # 3 rows, 3 columns, 2 diagonals
        assert len([line for line in LINES if len(line) == 3]) == 8
