def _actual(matrix: list[list]) -> list[tuple[int, int]]:
    return [
        (row, col)
        for row, line in enumerate(matrix)
        for col, value in enumerate(line)
        if value == 1
    ]
