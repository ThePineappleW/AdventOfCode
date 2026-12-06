import sys
import time
from collections.abc import Callable
from io import StringIO
from pathlib import Path


class AOCrunner:
    """A runner for Advent of Code."""

    def __init__(
        self,
        testcase: str,
        inputfile: str | Path | None = None,
        testcase2: str | None = None,
        parse: Callable | None = None,
        parse2: Callable | None = None,
    ):
        if inputfile:
            self.inputfile = Path(inputfile)
        else:
            # This is a hack to get the name of the running file.
            # It assumes that you don't try to use this class in a weird way.
            filename = Path(sys._getframe(1).f_globals["__file__"]).stem
            self.inputfile = (
                Path(sys.path[0]) / Path("inputs") / Path(f"{filename}.txt")
            )

        self.testcase = testcase
        self.testcase2 = testcase2

        if parse is not None:
            self.parse1 = parse
        else:
            self.parse1 = lambda x: x
        if parse2 is not None:
            self.parse2 = parse2
        else:
            self.parse2 = self.parse1

    def _test(
        self, part: int, solver: Callable, expected: int, *args, **kwargs
    ) -> None:
        if part == 1:
            test_input = self.testcase
            parser = self.parse1
        else:
            test_input = self.testcase2 or self.testcase
            parser = self.parse2

        actual = solver(parser(StringIO(test_input)), *args, **kwargs)
        assert actual == expected, f"Part {part}: Expected {expected}, got {actual}."

    def _solve(
        self, part: int, solver: Callable, report_time: bool = True, *args, **kwargs
    ) -> None:
        if part == 1:
            parser = self.parse1
        else:
            parser = self.parse2

        with open(self.inputfile, "r", encoding="utf-8") as f:
            start = time.time()
            ans = solver(parser(f), *args, **kwargs)
            duration = time.time() - start
            print(f"Part {part}: {ans} in {duration:.3f}s")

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
