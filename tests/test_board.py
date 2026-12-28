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

    @pytest.mark.parametrize("pos", [(20, 0), (0, 10)])
    def test_allocate_at_right_after_last_row_or_col(self, board, pos):
        with pytest.raises(OutOfRangePlacement):
            board.allocate(pos)

    @pytest.mark.parametrize("pos", [(20, 0), (0, 10)])
    def test_dislocate_at_right_after_last_row_or_col(self, board, pos):
        with pytest.raises(OutOfRangePlacement):
            board.dislocate(pos)


class TestBoardFall:
    def test_falling_tetromino_after_generation(self, board):
        board.generate_tetromino("I", (0, 0))
        board.fall()

        expected = [(1, 0), (1, 1), (1, 2), (1, 3)]
        actual = _actual(board.matrix)

        assert expected == actual

    def test_falling_tetromino_and_collision(self, board):
        board.matrix[1][1] = 1
        board.matrix[1][2] = 1
        board.generate_tetromino("I", (0, 0))
        with pytest.raises(CollisionDetected):
            board.fall()

    def test_tetromino_attrs_after_2_times_fall(self, board):
        board.generate_tetromino("I", (0, 0))
        board.fall()
        board.fall()

        expected = [(2, 0), (2, 1), (2, 2), (2, 3)]
        actual = _actual(board.matrix)

        assert expected == actual

    def test_fall_two_tetrominoes_at_same_time(self, board):
        with pytest.raises(CantHaveTwoTetrominoesAtSameTime):
            board.generate_tetromino("I", (0, 0))
            board.generate_tetromino("I", (0, 4))

    def test_fall_after_last_fall_collides_with_board(self, board):
        board.generate_tetromino("I", (0, 0))
        with pytest.raises(CollisionDetected):
            for _ in range(20):
                board.fall()
        board.generate_tetromino("I", (0, 4))

    def test_fall_to_bottom_after_last_fall_collodes_with_board(self, board):
        board.generate_tetromino("I", (0, 0))
        with pytest.raises(CollisionDetected):
            for _ in range(20):
                board.fall()
        board.generate_tetromino("I", (0, 0))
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
        board.rotate_falling_piece("clockwise")
        actual = _actual(board.matrix)
        expected = [(0, 1), (1, 0), (1, 1), (2, 1)]

        assert actual == expected


class TestBoardRotation:
    def test_rotate_T_clockwise(self, board):
        board.generate_tetromino("T", (5, 3))
        board.rotate_falling_piece("clockwise")

        expected = [(4, 4), (5, 3), (5, 4), (6, 4)]
        assert sorted(_actual(board.matrix)) == expected

    def test_rotate_T_counterclockwise(self, board):
        board.generate_tetromino("T", (5, 3))
        board.rotate_falling_piece("counterclockwise")

        expected = [(4, 4), (5, 4), (5, 5), (6, 4)]
        assert sorted(_actual(board.matrix)) == expected

    def test_rotate_clockwise_then_counterclockwise_returns_to_spawn(self, board):
        board.generate_tetromino("T", (5, 3))
        board.rotate_falling_piece("clockwise")
        board.rotate_falling_piece("counterclockwise")

        expected = [(5, 3), (5, 4), (5, 5), (6, 4)]
        assert sorted(_actual(board.matrix)) == expected

    @pytest.mark.parametrize(
        "kind, expected",
        [
            ("I", [(4, 6), (5, 6), (6, 6), (7, 6)]),
            ("O", [(5, 5), (5, 6), (6, 5), (6, 6)]),
            ("T", [(4, 6), (5, 5), (5, 6), (6, 6)]),
            ("L", [(6, 4), (6, 5), (6, 6), (7, 4)]),
            ("J", [(5, 4), (6, 4), (6, 5), (6, 6)]),
            ("Z", [(4, 6), (5, 5), (5, 6), (6, 5)]),
            ("S", [(4, 4), (5, 4), (5, 5), (6, 5)]),
        ],
    )
    def test_rotate_every_piece_type_clockwise(self, board, kind, expected):
        board.generate_tetromino(kind, (5, 5))
        board.rotate_falling_piece("clockwise")

        assert sorted(_actual(board.matrix)) == expected

    def test_rotate_O_stays_unchanged(self, board):
        board.generate_tetromino("O", (5, 5))
        before = [row[:] for row in board.matrix]
        board.rotate_falling_piece("clockwise")
        assert board.matrix == before

        board.rotate_falling_piece("counterclockwise")
        assert board.matrix == before

    def test_rotation_blocked_by_wall(self, board):
        board.generate_tetromino("L", (5, 0))
        with pytest.raises(CollisionDetected):
            board.rotate_falling_piece("clockwise")

    def test_rotation_blocked_by_floor(self, board):
        board.generate_tetromino("I", (19, 0))
        with pytest.raises(CollisionDetected):
            board.rotate_falling_piece("clockwise")

    def test_rotation_blocked_by_locked_cells(self, board):
        board.matrix[4][4] = 1
        board.generate_tetromino("T", (5, 3))
        with pytest.raises(CollisionDetected):
            board.rotate_falling_piece("clockwise")

    def test_board_unchanged_after_blocked_rotation(self, board):
        board.matrix[4][4] = 1
        board.generate_tetromino("T", (5, 3))
        before_matrix = [row[:] for row in board.matrix]
        before_active = board._active

        with pytest.raises(CollisionDetected):
            board.rotate_falling_piece("clockwise")

        assert board.matrix == before_matrix
        assert board._active == before_active

    def test_new_piece_rotates_after_previous_one_locked(self, board):
        board.generate_tetromino("T", (18, 0))
        with pytest.raises(CollisionDetected):
            board.fall()
        locked = [(18, 0), (18, 1), (18, 2), (19, 1)]

        board.generate_tetromino("T", (5, 3))
        board.rotate_falling_piece("clockwise")

        rotated = [(4, 4), (5, 3), (5, 4), (6, 4)]
        assert sorted(_actual(board.matrix)) == sorted(locked + rotated)
