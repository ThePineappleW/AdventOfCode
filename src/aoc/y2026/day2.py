from collections.abc import Iterable

from aoc.utils import AOCrunner

TESTCASE = "obbvb"  #  16
TESTCASE2 = "rybryb"  # 32


def parse(f) -> str:
    return f.read().strip()


def color_distance(c1: str, c2: str, path: str = "roygbv") -> int:
    idx1 = path.index(c1)
    idx2 = path.index(c2)
    if idx2 > idx1:
        return idx2 - idx1
    else:
        return len(path) - (idx1 - idx2)


def total_distance(program: Iterable[str], starting_color="r") -> int:
    distance = 0
    current = starting_color
    for target in program:
        distance += color_distance(current, target)
        current = target

    return distance


def optimal_distance(program: str, starting_color="r") -> int:
    new_program = sorted(
        program, key=lambda c: color_distance(starting_color, c), reverse=True
    )
    return total_distance(new_program, starting_color)


def main():
    aoc = AOCrunner(TESTCASE, testcase2=TESTCASE2, parse=parse)
    aoc.part1(total_distance, 16)
    aoc.part2(optimal_distance, 32)


if __name__ == "__main__":
    main()
