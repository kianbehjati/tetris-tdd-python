lazy import pytest

from board.exceptions import NegativePlacementNotAllowed
from tests.common import _actual
from tetromino.exceptions import UnknownTetrominoError


class TestTetromino:
    def test_generate_tetromino_I_placement(self, board):
        board.generate_tetromino("I", (0, 0))
        expected = [(0, 0), (0, 1), (0, 2), (0, 3)]
        actual = _actual(board.matrix)
        assert expected == actual

    def test_generate_tetromino_O_placement(self, board):
        board.generate_tetromino("O", (0, 0))
        expected = [(0, 0), (0, 1), (1, 0), (1, 1)]
        actual = _actual(board.matrix)
        assert expected == actual

    def test_generate_tetromino_L_placement(self, board):
        board.generate_tetromino("L", (0, 0))
        expected = [(0, 0), (1, 0), (2, 0), (2, 1)]
        actual = _actual(board.matrix)
        assert expected == actual

    def test_generate_tetromino_J_placement(self, board):
        board.generate_tetromino("J", (0, 1))
        expected = [(0, 1), (1, 1), (2, 0), (2, 1)]
        actual = _actual(board.matrix)
        assert expected == actual

    def test_generate_tetromino_T_placement(self, board):
        board.generate_tetromino("T", (0, 0))
        expected = [(0, 0), (0, 1), (0, 2), (1, 1)]
        actual = _actual(board.matrix)
        assert expected == actual

    def test_generate_tetromino_Z_placement(self, board):
        board.generate_tetromino("Z", (0, 0))
        expected = [(0, 0), (0, 1), (1, 1), (1, 2)]
        actual = _actual(board.matrix)
        assert expected == actual

    def test_generate_tetromino_S_placement(self, board):
        board.generate_tetromino("S", (0, 1))
        expected = [(0, 1), (0, 2), (1, 0), (1, 1)]
        actual = _actual(board.matrix)
        assert expected == actual

    def test_generate_unknown_tetromino_X_placement(self, board):
        with pytest.raises(UnknownTetrominoError):
            board.generate_tetromino("X", (0, 0))

    @pytest.mark.parametrize(
        "tetromino, placement",
        [
            (tetromino, placement)
            for tetromino in ("I", "O", "L", "J", "T", "Z", "S")
            for placement in ((-1, 0), (0, -1))
        ]
        + [("J", (0, 0)), ("S", (0, 0))],
    )
    def test_generate_out_of_the_place_tetromino(self, board, tetromino, placement):
        with pytest.raises(NegativePlacementNotAllowed):
            board.generate_tetromino(tetromino, placement)
