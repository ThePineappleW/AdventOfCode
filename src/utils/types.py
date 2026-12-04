from __future__ import annotations

from abc import abstractmethod, ABC
from dataclasses import dataclass
from math import sqrt


class Posn(ABC):
    @abstractmethod
    def distance(self, other: Posn) -> float:
        pass


@dataclass(frozen=True)
class Posn2D(Posn):
    x: int
    y: int

    def __repr__(self):
        return f"({self.x}, {self.y})"

    def distance(self, other: Posn) -> float:
        return sqrt((other.x - self.x) ** 2 + (other.y - self.y) ** 2)


@dataclass(frozen=True)
class Posn3D(Posn):
    x: int
    y: int
    z: int

    def __repr__(self):
        return f"({self.x}, {self.y}, {self.z})"

    def distance(self, other: Posn) -> float:
        return sqrt(
                (other.x - self.x) ** 2 + (other.y - self.y) ** 2 + (other.z - self.z) ** 2
        )

class Window:
    @staticmethod
    def slide_centered(arr, shape):
        """
        Yields a sliding window centered on each element of the array.
        The window will have maximum size equal to self.shape,
        but the size will be smaller around the edges.
        """
        assert shape[0] % 2 != 0, "Window dimensions must be odd!"
        assert shape[1] % 2 != 0, "Window dimensions must be odd!"

        row_offset = shape[0] // 2
        col_offset = shape[1] // 2
        n = len(arr)
        m = len(arr[0])
        for i in range(n):
            upper_row = max(0, i - row_offset)
            lower_row = min(n, i + row_offset)
            rows = arr[upper_row : lower_row + 1]
            for j in range(m):
                left_col = max(0, j - col_offset)
                right_col = min(m, j + col_offset)

                yield [row[left_col : right_col + 1] for row in rows]