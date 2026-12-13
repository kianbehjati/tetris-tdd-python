from board.exceptions import (
    NegativePlacementNotAllowed,
    NonEmptySlotAllocation,
    OutOfRangePlacement,
)
from tetromino.exceptions import UnknownTetrominoError
from tetromino.piece import Piece


class Board:
    def __init__(self):
        self.matrix: list[list[int]] = [[0 for _ in range(10)] for _ in range(20)]

    def is_empty(self) -> bool:
        for row in self.matrix:
            for col in row:
                if col != 0:
                    return False
        return True

    def allocate(self, pos: tuple[int, int]):
        if (pos[0] > 20) or (pos[1] > 10):
            raise OutOfRangePlacement
        if (pos[0] < 0) or (pos[1] < 0):
            raise NegativePlacementNotAllowed

        slot = self.matrix[pos[0]][pos[1]]
        if not slot:
            self.matrix[pos[0]][pos[1]] = 1
        else:
            raise NonEmptySlotAllocation
        # todo : out_of_the_board_allocation_exception

    def dislocate(self, pos: tuple[int, int]):
        if (pos[0] > 20) or (pos[1] > 10):
            raise OutOfRangePlacement
        if (pos[0] < 0) or (pos[1] < 0):
            raise NegativePlacementNotAllowed
        self.matrix[pos[0]][pos[1]] = 0

    def generate_tetromino(self, tetrominoe: str, pos: tuple[int, int]) -> int:
        p = Piece(self)
        match tetrominoe.lower():
            case "i":
                p.I(pos)
            case "o":
                p.O(pos)
            case "l":
                p.L(pos)
            case "j":
                p.J(pos)
            case "t":
                p.T(pos)
            case "z":
                p.Z(pos)
            case "s":
                p.S(pos)
            case _:
                raise UnknownTetrominoError
