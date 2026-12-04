"""
A logger which asbstracts verbose controls to make optional outputs easier.
"""
import time
from collections.abc import Callable
from pprint import pprint
from typing import TextIO, TypeVar

T = TypeVar("T")

class Logger:
    def __init__(self, verbose: int | bool = 1, out : TextIO | None = None):
        self.verbose = int(verbose)
        self.out = out

    def print(self, *args, level: int = 1, **kwargs) -> None:
        if level <= self.verbose:
            print(*args, **kwargs, file=self.out)

    def pprint(self, *args, level: int = 1, **kwargs) -> None:
        if level <= self.verbose:
            pprint(*args, **kwargs, stream=self.out)
    
    def timeit(self, thunk: Callable[[], T], message: str, level: int = 1, **kwargs) -> T:
        if level <= self.verbose:
            print(f"{message}... ", file=self.out)
        start = time.time()
        result = thunk()
        duration = time.time() - start
        if level <= self.verbose:
            print(f"Done in {duration:.2f}s", file=self.out)
        return result

class DummyLogger(Logger):
    def __init__(self):
        super().__init__(False,)

    def print(self, *args, level: int = 1, **kwargs):
        pass

    def pprint(self, *args, level: int = 1, **kwargs):
        pass

    def timeit(
        self, thunk: Callable[[], T], message: str, level: int = 1, **kwargs
    ) -> T:
        return thunk()