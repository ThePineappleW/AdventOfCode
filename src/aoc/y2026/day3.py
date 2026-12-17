import itertools
from typing import TextIO

from aoc.utils import AOCrunner

TESTCASE = """#.#.#
.....
#.#.#
.....
#.#.#"""

TESTCASE2 = """#.###
.##.#
##.##
.#.#.
.##.#"""

type Tree = tuple[int, int]


def parse(f: TextIO) -> set[Tree]:
    trees = set()
    for row, line in enumerate(f):
        for col, slot in enumerate(line):
            if slot == "#":
                trees.add((row, col))
    return trees


def count_squares(trees: set[Tree], rotate: bool = False) -> int:
    count = 0
    for top_left, bottom_right in itertools.combinations(trees, 2):
        x1, y1 = top_left
        x2, y2 = bottom_right

        # TL --> BR : (dx, dy)
        dx, dy = x2 - x1, y2 - y1

        if (not rotate) and abs(dx) != abs(dy):
            continue

        # To rotate: swap x and -y
        dx_90, dy_90 = -dy, dx

        mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2

        top_right = mid_x + dx_90 / 2, mid_y + dy_90 / 2
        bottom_left = mid_x - dx_90 / 2, mid_y - dy_90 / 2

        if top_right in trees and bottom_left in trees:
            count += 1

    return count // 2


def main():
    aoc = AOCrunner(TESTCASE, testcase2=TESTCASE2, parse=parse)
    aoc.part1(count_squares, 5)
    aoc.part2(count_squares, 5, rotate=True)


if __name__ == "__main__":
    main()
