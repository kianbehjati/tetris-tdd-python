from dataclasses import dataclass

from tetromino.exceptions import UnknownTetrominoError

CLOCKWISE = "clockwise"
COUNTERCLOCKWISE = "counterclockwise"

# Offsets (row, col) around each piece's pivot in its spawn orientation.
SHAPES: dict[str, tuple[tuple[int, int], ...]] = {
    "I": ((0, -1), (0, 0), (0, 1), (0, 2)),
    "O": ((0, 0), (0, 1), (1, 0), (1, 1)),
    "T": ((0, -1), (0, 0), (0, 1), (1, 0)),
    "L": ((-1, 0), (0, 0), (1, 0), (1, 1)),
    "J": ((-1, 0), (0, 0), (1, 0), (1, -1)),
    "Z": ((0, -1), (0, 0), (1, 0), (1, 1)),
    "S": ((0, 0), (0, 1), (1, -1), (1, 0)),
}

# Offset from the placement position passed to generate_tetromino to the pivot.
PIVOT_OFFSETS: dict[str, tuple[int, int]] = {
    "I": (0, 1),
    "O": (0, 0),
    "T": (0, 1),
    "L": (1, 0),
    "J": (1, 0),
    "Z": (0, 1),
    "S": (0, 0),
}


def _kind(kind: str) -> str:
    normalized = kind.upper()
    if normalized not in SHAPES:
        raise UnknownTetrominoError
    return normalized


def spawn_pivot(kind: str, place: tuple[int, int]) -> tuple[int, int]:
    kind = _kind(kind)
    row_offset, col_offset = PIVOT_OFFSETS[kind]
    return place[0] + row_offset, place[1] + col_offset


def spawn_cells(kind: str, place: tuple[int, int]) -> list[tuple[int, int]]:
    pivot = spawn_pivot(kind, place)
    return [(pivot[0] + row, pivot[1] + col) for row, col in SHAPES[_kind(kind)]]


def rotate_offsets(
    offsets: tuple[tuple[int, int], ...],
    direction: str,
) -> tuple[tuple[int, int], ...]:
    if direction == CLOCKWISE:
        return tuple((col, -row) for row, col in offsets)
    if direction == COUNTERCLOCKWISE:
        return tuple((-col, row) for row, col in offsets)
    raise ValueError(f"Unknown rotation direction: {direction!r}")


def rotate_piece(
    kind: str,
    offsets: tuple[tuple[int, int], ...],
    direction: str,
) -> tuple[tuple[int, int], ...]:
    kind = _kind(kind)
    if direction not in (CLOCKWISE, COUNTERCLOCKWISE):
        raise ValueError(f"Unknown rotation direction: {direction!r}")
    if kind == "O":
        return tuple(offsets)
    return rotate_offsets(offsets, direction)


@dataclass(frozen=True)
class ActivePiece:
    kind: str
    pivot: tuple[int, int]
    rotation: int = 0

    def __post_init__(self):
        kind = _kind(self.kind)
        object.__setattr__(self, "kind", kind)
        object.__setattr__(self, "rotation", self.rotation % 4)

    @classmethod
    def from_placement(cls, kind: str, place: tuple[int, int]) -> ActivePiece:
        kind = _kind(kind)
        return cls(kind, spawn_pivot(kind, place))

    def offsets(self) -> tuple[tuple[int, int], ...]:
        offsets = SHAPES[self.kind]
        if self.kind == "O":
            return offsets
        for _ in range(self.rotation):
            offsets = rotate_offsets(offsets, CLOCKWISE)
        return offsets

    def cells(self) -> list[tuple[int, int]]:
        return [
            (self.pivot[0] + row, self.pivot[1] + col) for row, col in self.offsets()
        ]

    def rotated(self, direction: str) -> ActivePiece:
        if direction not in (CLOCKWISE, COUNTERCLOCKWISE):
            raise ValueError(f"Unknown rotation direction: {direction!r}")
        if self.kind == "O":
            return ActivePiece(self.kind, self.pivot, self.rotation)
        delta = 1 if direction == CLOCKWISE else -1
        return ActivePiece(
            self.kind,
            self.pivot,
            (self.rotation + delta) % 4,
        )

    def moved(self, row_delta: int, col_delta: int) -> ActivePiece:
        return ActivePiece(
            self.kind,
            (self.pivot[0] + row_delta, self.pivot[1] + col_delta),
            self.rotation,
        )
