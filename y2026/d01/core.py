from collections import Counter, defaultdict
from math import prod

from aocd.models import Puzzle, User

from common.config import settings

puzzle = Puzzle(
    year=2026,
    day=1,
    user=User(token=settings.AOC_SESSION.get_secret_value()),
)


def load_input(is_test: bool = False) -> str:
    if is_test:
        with open(settings.BASE_DIR / "y2026/d01/test.txt") as fh:
            return fh.read().strip()

    return puzzle.input_data


def part1(data: str):
    lines = [int(d) for d in data.split("\n")]
    top_n = 3
    lut = Counter()
    for u in lines:
        lut[u] += 1

    most_common = lut.most_common(top_n)
    out = prod([c[0] for c in most_common])
    print(out)
    return out


def part2(data: str):
    lines = [int(d) for d in data.split("\n")]
    bottom_n = 3
    lut = Counter()
    for u in lines:
        lut[u] += 1

    least_common = lut.most_common()[::-1][:bottom_n]
    out = prod([c[0] for c in least_common])
    print(out)
    return out
