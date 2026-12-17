import re
from collections.abc import Callable
from typing import TextIO

from aoc.utils import AOCrunner

TESTCASE = "[9] [*9] [/2] [1->9] [oct] [bksp]"

type Button = Callable[[int], int]


def button_factory(button_text: str) -> Button:
    """Takes in the content of a button, excluding the [ ], and produces the appropriate function."""
    match list(button_text):
        case ["*", n]:
            return lambda value: value * int(n)
        case ["/", n]:
            return lambda value: value // int(n)
        case [a, "-", ">", b]:
            return lambda value: int(str(value).replace(a, b))
        case ["o", "c", "t"]:
            return lambda value: int(oct(value)[2:])
        case ["b", "k", "s", "p"]:
            return lambda value: value // 10
        case [n]:
            return lambda value: value * 10 + int(n)
        case _:
            raise ValueError(f"Invalid button: [{button_text}]")


def parse(f: TextIO) -> list[Button]:
    button_pattern = r"\[(.{1,4})\]"
    buttons = []
    for group in re.findall(button_pattern, f.read()):
        button = button_factory(group)
        buttons.append(button)
    return buttons


def button_score(
    buttons: list[Button], max_steps: int = 3, max_value: int | None = None
) -> int:
    """
    Computes the numbers that can be obtained with <= n button presses and sums them.
    To allow any number of buttons, use -1 for `max_steps`.
    """
    seen = {0}
    previous_length = 1
    i = 0

    while i != max_steps:
        i += 1
        current_step = set()
        print(len(seen))

        for button in buttons:
            for value in seen:
                result = button(value)
                if (not max_value) or result <= max_value:
                    current_step.add(result)

        seen |= current_step

        if len(seen) == previous_length:
            # If we didn't add any new values, terminate.
            print(i, "-", len(seen))
            return sum(seen)
        else:
            previous_length = len(seen)

    return sum(seen)


def main():
    aoc = AOCrunner(TESTCASE, parse=parse)
    aoc.part1(button_score, 4268)
    aoc.part2(button_score, 35332647, max_steps=-1, max_value=9999)


if __name__ == "__main__":
    main()
