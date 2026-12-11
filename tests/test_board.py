import pytest

from board.board import Board
from board.exceptions import NonEmptySlotAllocation


@pytest.fixture
def board() -> Board:
    return Board()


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

    def test_generate_tetromino_I_placement(self, board):
        board.generate_tetromino("I", (0, 0))
        counter = 0
        for _, val in enumerate(board.matrix[0]):
            if val == 1:
                counter += 1
                continue
        assert counter == 4

    def test_generate_tetromino_O_placement(self, board):
        board.generate_tetromino("O", (0, 0))
        counter = 0
        for row_index, i in enumerate(board.matrix):
            for index, val in enumerate(i):
                if (row_index in [0, 1] and index in [0, 1]) and val == 1:  ##
                    counter += 1
                    continue
        assert counter == 4
