from board.exceptions import (
    CantHaveTwoTetrominoesAtSameTime,
    CollisionDetected,
    NegativePlacementNotAllowed,
    NonEmptySlotAllocation,
    OutOfRangePlacement,
)
from tetromino.exceptions import UnknownTetrominoError
from tetromino.piece import Piece


class Board:
    def __init__(self):
        self.matrix: list[list[int]] = [[0 for _ in range(10)] for _ in range(20)]
        self._falling_piece: str | None = None
        self._falling_piece_pos: list[tuple[int, int]] | None = None
        self._falling_piece_direction: str = "default"

    def set_falling_piece(
        self,
        pos: list[tuple[int, int]] | None,
        piece: str | None,
        direction: str = "default",
    ):
        if pos is None and piece is None:
            self._falling_piece = None
            self._falling_piece_pos = None
            return

        if self._falling_piece:
            raise CantHaveTwoTetrominoesAtSameTime
        self._falling_piece_pos = pos
        self._falling_piece = piece
        self._falling_piece_direction = direction

    def rotate_falling_piece(self, direction: str):
        match self._falling_piece.lower():
            case "t":
                match self._falling_piece_direction:
                    case "default":
                        if direction == "clockwise":
                            self.dislocate(self._falling_piece_pos[2])
                            self.allocate(
                                (
                                    self._falling_piece_pos[1][0] - 1,
                                    self._falling_piece_pos[1][1],
                                ),
                            )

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

    def fall(self):
        if self._falling_piece_pos is None:
            return

        for pos in self._falling_piece_pos:
            try:
                if (pos[0] + 1, pos[1]) in self._falling_piece_pos:
                    continue
                if self.matrix[pos[0] + 1][pos[1]]:
                    raise CollisionDetected
            except IndexError, CollisionDetected:
                self.set_falling_piece(None, None)
                raise CollisionDetected
        for pos in self._falling_piece_pos:
            self.dislocate(pos)
            # two seperate for loops to avoid NonEmptySlotAllocation
        for index, pos in enumerate(self._falling_piece_pos):
            self.allocate((pos[0] + 1, pos[1]))
            self._falling_piece_pos[index] = (pos[0] + 1, pos[1])

    def check(self):
        for row, line in enumerate(self.matrix):
            is_full = 0
            for col in line:
                if col:
                    is_full += 1
            if is_full != 10:
                continue
            for col, _ in enumerate(line):
                self.dislocate((row, col))
        for row, line in enumerate(self.matrix[::-1]):
            for col, val in enumerate(line):
                if val == 1:
                    # since row is for reverse of self.matrix, 19 - row gives real row numbers
                    self.dislocate((19 - row, col))
                    self.allocate((19 - row + 1, col))
