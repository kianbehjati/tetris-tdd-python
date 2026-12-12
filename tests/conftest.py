import pytest

from board.board import Board


@pytest.fixture
def board() -> Board:
    return Board()
