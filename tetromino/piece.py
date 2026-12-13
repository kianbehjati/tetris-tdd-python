from typing import TYPE_CHECKING

from board.exceptions import NonEmptySlotAllocation

if TYPE_CHECKING:
    from board.board import Board


class Piece:
    def __init__(self, board: Board):
        self.board = board

    def I(self, place: tuple[int, int]):  # horizontal I
        for counter in range(4):
            try:
                self.board.allocate((place[0], place[1] + counter))
            except NonEmptySlotAllocation:
                print("Collision with an other slot")

    def L(self, place: tuple[int, int]):
        try:
            for counter in range(3):
                self.board.allocate((place[0] + counter, place[1]))
            self.board.allocate((place[0] + 2, place[1] + 1))
        except NonEmptySlotAllocation:
            print("Collision with an other slot")

    def O(self, place: tuple[int, int]):
        for counter in range(2):
            try:
                self.board.allocate((place[0] + counter, place[1]))
                self.board.allocate((place[0] + counter, place[1] + 1))
            except NonEmptySlotAllocation:
                print("Collision with an other slot")

    def J(self, place: tuple[int, int]):
        try:
            for counter in range(3):
                self.board.allocate((place[0] + counter, place[1]))
            self.board.allocate((place[0] + 2, place[1] - 1))
        except NonEmptySlotAllocation:
            print("Collision with an other slot")

    def T(self, place: tuple[int, int]):
        try:
            for counter in range(3):
                self.board.allocate((place[0], place[1] + counter))
            self.board.allocate((place[0] + 1, place[1] + 1))
        except NonEmptySlotAllocation:
            print("Collision with an other slot")

    def Z(self, place: tuple[int, int]):
        try:
            for counter in range(2):
                self.board.allocate((place[0], place[1] + counter))
            for counter in range(1, 3):
                self.board.allocate((place[0] + 1, place[1] + counter))
        except NonEmptySlotAllocation:
            print("Collision with an other slot")

    def S(self, place: tuple[int, int]):
        try:
            for counter in range(2):
                self.board.allocate((place[0], place[1] + counter))
            self.board.allocate((place[0] + 1, place[1] - 1))
            self.board.allocate((place[0] + 1, place[1]))
        except NonEmptySlotAllocation:
            print("Collision with an other slot")
