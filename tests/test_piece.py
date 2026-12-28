import pytest

from tetromino.piece import (
    CLOCKWISE,
    COUNTERCLOCKWISE,
    SHAPES,
    ActivePiece,
    rotate_offsets,
    rotate_piece,
    spawn_cells,
)


class TestPieceShapes:
    def test_every_piece_has_four_offsets(self):
        assert set(SHAPES) == {"I", "O", "T", "L", "J", "Z", "S"}
        for offsets in SHAPES.values():
            assert len(offsets) == 4

    @pytest.mark.parametrize(
        "kind, placement, expected",
        [
            ("I", (0, 0), [(0, 0), (0, 1), (0, 2), (0, 3)]),
            ("O", (0, 0), [(0, 0), (0, 1), (1, 0), (1, 1)]),
            ("L", (0, 0), [(0, 0), (1, 0), (2, 0), (2, 1)]),
            ("J", (0, 1), [(0, 1), (1, 1), (2, 0), (2, 1)]),
            ("T", (0, 0), [(0, 0), (0, 1), (0, 2), (1, 1)]),
            ("Z", (0, 0), [(0, 0), (0, 1), (1, 1), (1, 2)]),
            ("S", (0, 1), [(0, 1), (0, 2), (1, 0), (1, 1)]),
        ],
    )
    def test_spawn_cells_match_current_generation(self, kind, placement, expected):
        assert sorted(spawn_cells(kind, placement)) == sorted(expected)


class TestPieceRotation:
    def test_T_rotates_clockwise_into_expected_shape(self):
        rotated = rotate_offsets(SHAPES["T"], CLOCKWISE)
        expected = [(-1, 0), (0, -1), (0, 0), (1, 0)]
        assert sorted(rotated) == expected

    @pytest.mark.parametrize("kind", sorted(SHAPES))
    def test_rotating_four_times_returns_original_shape(self, kind):
        offsets = SHAPES[kind]
        rotated = offsets
        for _ in range(4):
            rotated = rotate_piece(kind, rotated, CLOCKWISE)
        assert sorted(rotated) == sorted(offsets)

    @pytest.mark.parametrize("kind", sorted(SHAPES))
    def test_clockwise_then_counterclockwise_returns_original_shape(self, kind):
        rotated = rotate_piece(kind, SHAPES[kind], CLOCKWISE)
        rotated = rotate_piece(kind, rotated, COUNTERCLOCKWISE)
        assert sorted(rotated) == sorted(SHAPES[kind])

    def test_O_stays_the_same_after_rotation(self):
        assert rotate_piece("O", SHAPES["O"], CLOCKWISE) == SHAPES["O"]
        assert rotate_piece("O", SHAPES["O"], COUNTERCLOCKWISE) == SHAPES["O"]


class TestActivePiece:
    def test_from_placement_cells_match_spawn_shape(self):
        piece = ActivePiece.from_placement("T", (0, 0))
        assert sorted(piece.cells()) == sorted([(0, 0), (0, 1), (0, 2), (1, 1)])

    def test_cells_uses_pivot_and_current_rotation(self):
        piece = ActivePiece("T", (5, 5), rotation=1)
        expected = [(4, 5), (5, 4), (5, 5), (6, 5)]
        assert sorted(piece.cells()) == sorted(expected)

    def test_rotated_returns_new_piece_without_changing_original(self):
        original = ActivePiece("T", (5, 5))
        original_cells = original.cells()

        rotated = original.rotated(CLOCKWISE)

        assert rotated is not original
        assert original.rotation == 0
        assert sorted(original.cells()) == sorted(original_cells)
        assert rotated.rotation == 1
        assert sorted(rotated.cells()) == sorted([(4, 5), (5, 4), (5, 5), (6, 5)])

    def test_rotated_counterclockwise_changes_rotation(self):
        original = ActivePiece("T", (5, 5))
        rotated = original.rotated(COUNTERCLOCKWISE)
        assert rotated.rotation == 3
        assert original.rotation == 0

    def test_O_rotated_stays_the_same(self):
        original = ActivePiece("O", (5, 5))
        rotated = original.rotated(CLOCKWISE)
        assert rotated is not original
        assert rotated.pivot == original.pivot
        assert sorted(rotated.cells()) == sorted(original.cells())

    def test_moved_returns_new_piece_without_changing_original(self):
        original = ActivePiece("I", (5, 5))
        moved = original.moved(1, 0)
        assert moved is not original
        assert original.pivot == (5, 5)
        assert moved.pivot == (6, 5)
        assert moved.rotation == original.rotation
