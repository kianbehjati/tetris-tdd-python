from board.exceptions import NonEmptySlotAllocation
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
        slot = self.matrix[pos[0]][pos[1]]
        if not slot:
            self.matrix[pos[0]][pos[1]] = 1
        else:
            raise NonEmptySlotAllocation
        # todo : out_of_the_board_allocation_exception

    def dislocate(self, pos: tuple[int, int]):
        self.matrix[pos[0]][pos[1]] = 0

    def generate_tetromino(self, tetrominoe: str, pos: tuple[int, int]) -> int:
        p = Piece(self)
        match tetrominoe.lower():
            case "i":
                p.I(pos)
            case "o":
                p.O(pos)
            case _:
                pass
