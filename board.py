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
        self.matrix[pos[0]][pos[1]] = 1
