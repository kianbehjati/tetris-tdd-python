from board import Board


# @pytest.fixture
class TestBoardAllocation:
    def test_empty_board(self):
        board = Board()
        assert board.is_empty() == True

    def test_non_empty_board(self):
        board = Board()
        board.allocate((1, 2))
        assert board.is_empty() == False
