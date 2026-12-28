from board.exceptions import (
    CantHaveTwoTetrominoesAtSameTime,
    CollisionDetected,
    NegativePlacementNotAllowed,
    NonEmptySlotAllocation,
    OutOfRangePlacement,
)
from tetromino.piece import ActivePiece


class Board:
    def __init__(self):
        self.matrix: list[list[int]] = [[0 for _ in range(10)] for _ in range(20)]
        self._active: ActivePiece | None = None

    def rotate_falling_piece(self, direction: str):
        if self._active is None:
            return
        candidate = self._active.rotated(direction)
        self._replace_active(candidate)

    def is_empty(self) -> bool:
        for row in self.matrix:
            for col in row:
                if col != 0:
                    return False
        return True

    def allocate(self, pos: tuple[int, int]):
        if (pos[0] >= 20) or (pos[1] >= 10):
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
        if (pos[0] >= 20) or (pos[1] >= 10):
            raise OutOfRangePlacement
        if (pos[0] < 0) or (pos[1] < 0):
            raise NegativePlacementNotAllowed
        self.matrix[pos[0]][pos[1]] = 0

    def _validate(self, cells, ignore=()):
        ignored = set(ignore)
        for row, col in cells:
            if row < 0 or row >= 20 or col < 0 or col >= 10:
                raise CollisionDetected
            if (row, col) in ignored:
                continue
            if self.matrix[row][col]:
                raise CollisionDetected

    def _replace_active(self, new_piece: ActivePiece):
        old_cells = self._active.cells() if self._active is not None else []
        new_cells = new_piece.cells()
        self._validate(new_cells, ignore=old_cells)
        for pos in old_cells:
            self.dislocate(pos)
        for pos in new_cells:
            self.allocate(pos)
        self._active = new_piece

    def generate_tetromino(self, tetrominoe: str, pos: tuple[int, int]):
        if self._active is not None:
            raise CantHaveTwoTetrominoesAtSameTime

        piece = ActivePiece.from_placement(tetrominoe, pos)
        cells = piece.cells()
        for row, col in cells:
            if row < 0 or col < 0:
                raise NegativePlacementNotAllowed
            if row >= 20 or col >= 10:
                raise OutOfRangePlacement
            if self.matrix[row][col]:
                raise NonEmptySlotAllocation
        for cell in cells:
            self.allocate(cell)
        self._active = piece

    def fall(self):
        if self._active is None:
            return
        moved = self._active.moved(1, 0)
        try:
            self._replace_active(moved)
        except CollisionDetected:
            self._active = None
            raise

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
