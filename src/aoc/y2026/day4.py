from itertools import batched, zip_longest
from typing import TextIO

from aoc.utils import AOCrunner

TESTCASE = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

TESTCASE2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""

type Barcode = str

WILDCARD = "?"


def parse(f: TextIO) -> list[Barcode]:
    return [line.strip() for line in f]


def parse2(f: TextIO) -> list[Barcode]:
    return ["".join(parse(f))]


def minimal_instructions(barcode: Barcode) -> tuple[int, Barcode]:
    for n in range(1, len(barcode)):
        batches = zip_longest(*batched(barcode, n=n), fillvalue=WILDCARD)

        instructions = []
        for batch in batches:
            unique = set(batch) - {WILDCARD}
            if len(unique) == 0:
                instructions.append(WILDCARD)
            elif len(unique) == 1:
                instructions.append(next(iter(unique)))
            else:
                break  # Load-bearing break. Failing fast reduces runtime by 10x.
        else:
            return n, "".join(instructions)

    return len(barcode), barcode


def total_instructions(barcodes: list[Barcode]) -> int:
    return sum(minimal_instructions(barcode)[0] for barcode in barcodes)


def main():
    aoc = AOCrunner(TESTCASE, testcase2=TESTCASE2, parse=parse, parse2=parse2)
    aoc.part1(total_instructions, 16)
    aoc.part2(total_instructions, 16)


if __name__ == "__main__":
    main()
