from enum import IntEnum
from typing import Literal, cast

from aocd.models import Puzzle, User

from common.config import settings

puzzle = Puzzle(
    year=2026,
    day=2,
    user=User(token=settings.AOC_SESSION.get_secret_value()),
)


def load_input(part: Literal[1, 2], is_test: bool = False) -> str:
    if is_test:
        with open(settings.BASE_DIR / f"y2026/d02/test_part{part:02}.txt") as fh:
            return fh.read().strip()

    return puzzle.input_data


type WaypointKey = Literal["R", "O", "Y", "G", "B", "V"]


class Waypoint(IntEnum):
    R = 0
    O = 1
    Y = 2
    G = 3
    B = 4
    V = 5


def part1(data: str):
    program = cast(
        list[WaypointKey],
        list(data.split("\n")[0].upper()),
    )
    cursor = Waypoint.R
    total_distance = 0
    for step in program:
        next_step = Waypoint[step]

        if cursor > next_step:
            total_distance += next_step + 6 - cursor
        elif cursor < next_step:
            total_distance += next_step - cursor
        else:
            total_distance += 6

        cursor = next_step

    print(total_distance)
    return total_distance


def part2(data: str):
    program = cast(
        list[WaypointKey],
        list(data.split("\n")[0].upper()),
    )
    opt_program: list[WaypointKey] = []
    cursor = Waypoint.R
    total_distance = 0

    # Waypoint maximization
    for step in program:
        next_step = Waypoint[step]
