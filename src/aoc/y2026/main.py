import argparse
import importlib


def run_day(day: int) -> None:
    try:
        module = importlib.import_module(f"{__package__}.day{day}")
    except ModuleNotFoundError as exc:
        if exc.name == f"{__package__}.day{day}":
            raise SystemExit(f"Day {day} not found.") from None
        raise

    module.main()


def main():
    ap = argparse.ArgumentParser("Advent of Code 2026")
    ap.add_argument("day", type=int, help="The numerical day to run.")
    args = ap.parse_args()
    run_day(args.day)
