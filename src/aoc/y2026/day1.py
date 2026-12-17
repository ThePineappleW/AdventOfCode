import math
from collections import Counter
from collections.abc import Iterable

from aoc.utils import AOCrunner

TESTCASE = """57
57
55
57
76
78
57
45
43
78
43 
76
43
78
57
45
57
76
43
43
76"""


def parse(f) -> Iterable[int]:
    yield from (int(line.strip()) for line in f)


def most_common(ids: Iterable[int], index: slice = slice(3)) -> int:
    """Computes the product of the most common IDs specified by idx."""
    counter = Counter(ids)
    common_items = [id_ for (id_, _) in counter.most_common()]
    return math.prod(common_items[index])


def main():
    aoc = AOCrunner(TESTCASE, parse=parse)
    aoc.part1(most_common, 186276)
    aoc.part2(most_common, 193050, index=slice(-3, None))


if __name__ == "__main__":
    main()
