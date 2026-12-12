import pytest

from board.exceptions import (
    NegativePlacementNotAllowed,
    NonEmptySlotAllocation,
    OutOfRangePlacement,
)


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
