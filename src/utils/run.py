from io import StringIO
from typing import Callable


class AOCrunner:
    """A runner for Advent of Code."""

    def __init__(self, inputfile: str, testcase: str, testcase2: str | None = None):
        self.inputfile = inputfile
        self.testcase = testcase
        self.testcase2 = testcase2

    def _test(self, part: int, solver: Callable, expected: int, *args, **kwargs) -> None:
        if part == 1:
            test_input = self.testcase
        else:
            test_input = self.testcase2 or self.testcase
        actual = solver(StringIO(test_input), *args, **kwargs)
        assert actual == expected, f"Part {part}: Expected {expected}, got {actual}."

    def _solve(self, part: int, solver: Callable, *args, **kwargs) -> None:
        with open(self.inputfile) as f:
            ans = solver(f, *args, **kwargs)
            print(f"Part {part}: {ans}")

    def testpart1(self, solver: Callable, expected: int, *args, **kwargs) -> None:
        """Use this method if test and solve have different inputs."""
        self._test(1, solver, expected, *args, **kwargs)

    def testpart2(self, solver: Callable, expected: int, *args, **kwargs) -> None:
        """Use this method if test and solve have different inputs."""
        self._test(2, solver, expected, *args, **kwargs)

    def solvepart1(self, solver: Callable, *args, **kwargs) -> None:
        """Use this method if test and solve have different inputs."""
        self._solve(1, solver, *args, **kwargs)

    def solvepart2(self, solver: Callable, *args, **kwargs) -> None:
        """Use this method if test and solve have different inputs."""
        self._solve(2, solver, *args, **kwargs)

    def part1(self, solver: Callable, expected: int, *args, **kwargs) -> None:
        """Use this method if test and solve have the same inputs."""
        self._test(1, solver, expected, *args, **kwargs)
        self._solve(1, solver, *args, **kwargs)

    def part2(self, solver: Callable, expected: int, *args, **kwargs) -> None:
        """Use this method if test and solve have the same inputs."""
        self._test(2, solver, expected, *args, **kwargs)
        self._solve(2, solver, *args, **kwargs)