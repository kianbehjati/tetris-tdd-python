import pytest

from board.exceptions import (
    CantHaveTwoTetrominoesAtSameTime,
    CollisionDetected,
    NegativePlacementNotAllowed,
    NonEmptySlotAllocation,
    OutOfRangePlacement,
)
from tests.common import _actual


class TestBoardAllocation:
    def test_empty_board(self, board):
        assert board.is_empty() == True

    def test_non_empty_board(self, board):
        board.allocate((1, 2))
        assert board.is_empty() == False

    def test_non_empty_slot_allocation(self, board):
        board.allocate((1, 2))
        with pytest.raises(NonEmptySlotAllocation):
            board.allocate((1, 2))

    def test_unallocate_slot(self, board):
        board.allocate((1, 2))
        board.dislocate((1, 2))
        assert board.is_empty() == True

    def test_allocated_negative(self, board):
        with pytest.raises(NegativePlacementNotAllowed):
            board.allocate((-1, -1))

    def test_dislocate_negative(self, board):
        with pytest.raises(NegativePlacementNotAllowed):
            board.dislocate((-1, -1))

    def test_allocate_not_on_the_board(self, board):
        with pytest.raises(OutOfRangePlacement):
            board.allocate((10 * 10, 10 * 10))

    def test_dislocate_not_on_the_board(self, board):
        with pytest.raises(OutOfRangePlacement):
            board.dislocate((10 * 10, 10 * 10))


class TestBoardFall:
    def test_falling_tetromino_after_generation(self, board):
        board.generate_tetromino("I", (0, 0))
        board.set_falling_piece(pos=[(0, 0), (0, 1), (0, 2), (0, 3)], piece="I")
        board.fall()

        expected = [(1, 0), (1, 1), (1, 2), (1, 3)]
        actual = _actual(board.matrix)

        assert expected == actual

    def test_falling_tetromino_and_collision(self, board):
        board.matrix[1][1] = 1
        board.matrix[1][2] = 1
        board.generate_tetromino("I", (0, 0))
        board.set_falling_piece(pos=[(0, 0), (0, 1), (0, 2), (0, 3)], piece="I")
        with pytest.raises(CollisionDetected):
            board.fall()

    def test_tetromino_attrs_after_2_times_fall(self, board):
        board.generate_tetromino("I", (0, 0))
        board.set_falling_piece(pos=[(0, 0), (0, 1), (0, 2), (0, 3)], piece="I")
        board.fall()
        board.fall()

        expected = [(2, 0), (2, 1), (2, 2), (2, 3)]
        actual = _actual(board.matrix)

        assert expected == actual

    def test_fall_two_tetrominoes_at_same_time(self, board):
        with pytest.raises(CantHaveTwoTetrominoesAtSameTime):
            board.generate_tetromino("I", (0, 0))
            board.set_falling_piece(
                pos=[(0, 0), (0, 1), (0, 2), (0, 3)],
                piece="I",
            )

            board.generate_tetromino("I", (0, 4))
            board.set_falling_piece(
                pos=[(0, 4), (0, 5), (0, 6), (0, 7)],
                piece="I",
            )

    def test_fall_after_last_fall_collides_with_board(self, board):
        board.generate_tetromino("I", (0, 0))
        board.set_falling_piece(
            pos=[(0, 0), (0, 1), (0, 2), (0, 3)],
            piece="I",
        )
        with pytest.raises(CollisionDetected):
            for _ in range(20):
                board.fall()
        board.generate_tetromino("I", (0, 4))
        board.set_falling_piece(
            pos=[(0, 4), (0, 5), (0, 6), (0, 7)],
            piece="I",
        )

    def test_fall_to_bottom_after_last_fall_collodes_with_board(self, board):
        board.generate_tetromino("I", (0, 0))
        board.set_falling_piece(
            pos=[(0, 0), (0, 1), (0, 2), (0, 3)],
            piece="I",
        )
        with pytest.raises(CollisionDetected):
            for _ in range(20):
                board.fall()
        board.generate_tetromino("I", (0, 0))
        board.set_falling_piece(
            pos=[(0, 0), (0, 1), (0, 2), (0, 3)],
            piece="I",
        )
        with pytest.raises(CollisionDetected):
            for _ in range(19):
                board.fall()
        actual = _actual(board.matrix)
        expected = [
            (18, 0),
            (18, 1),
            (18, 2),
            (18, 3),
            (19, 0),
            (19, 1),
            (19, 2),
            (19, 3),
        ]
        assert actual == expected

    def test_dislocate_cols_in_row_after_row_is_filled(self, board):
        for index in range(10):
            board.matrix[19][index] = 1

        board.check()

        actual = _actual(board.matrix)
        expected = []

        assert actual == expected

    def test_sync_after_check_after_row_filled(self, board):
        for index in range(10):
            if (index % 2) == 0:
                board.matrix[18][index] = 1
            board.matrix[19][index] = 1
        board.check()
        actual = _actual(board.matrix)
        expected = [(19, 0), (19, 2), (19, 4), (19, 6), (19, 8)]

        assert actual == expected

    def test_falling_piece_rotation_T(self, board):
        board.generate_tetromino("T", (1, 0))
        board.set_falling_piece([(1, 0), (1, 1), (1, 2), (2, 1)], "T")
        board.rotate_falling_piece("clockwise")
        actual = _actual(board.matrix)
        expected = [(0, 1), (1, 0), (1, 1), (2, 1)]

        assert actual == expected
