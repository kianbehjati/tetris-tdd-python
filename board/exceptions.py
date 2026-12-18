class NonEmptySlotAllocation(Exception):
    """You can't allocate to a non-empty slot"""


class NegativePlacementNotAllowed(Exception):
    """You can't pass negative position to allocate or dislocate"""


class OutOfRangePlacement(Exception):
    """You can't allocate or dislocate to positions not on the board"""


class CollisionDetected(Exception):
    """Tetromino CollisionDetected"""


class CantHaveTwoTetrominoesAtSameTime(Exception):
    """Can't Have Two Tetrominoes At Same Time"""
