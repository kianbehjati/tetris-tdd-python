# Tetris TDD Practice

This is a small project I'm using to practice TDD while building Tetris in Python.
I'm focusing on the board logic first instead of jumping straight into a GUI.

## How I worked

I tried to follow the usual TDD loop: write a test, watch it fail, write the
smallest code that makes it pass, then clean things up. A lot of the early
commits are just tests for placement, falling, collisions, and clearing rows
followed by the code needed for them.

## Project layout

- `board/` - the `Board` class, matrix handling, falling, row clearing, validation
- `tetromino/` - piece shapes, rotation helpers, `ActivePiece`, exceptions
- `tests/` - pytest tests for board behavior, generation, shapes, and rotation

## A note on LLM help

I used an LLM to help with the rotation implementation and the refactor around
it (the `ActivePiece` class and shape offsets). The rest of the project and the
TDD process are my own practice work. I still went through the rotation plan
step by step and kept the existing tests passing along the way.

## Running the tests

The project uses `uv` and pytest. With Python 3.15 available:

```bash
uv sync
uv run pytest
```

## Current state

The board can allocate cells, generate all seven tetrominoes, move the active
piece down, lock it on collision, rotate it clockwise/counterclockwise, and
clear full rows. There's no renderer or input loop yet, so `main.py` is just a
placeholder for now.
