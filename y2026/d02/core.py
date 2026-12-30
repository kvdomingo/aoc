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


WAYPOINT_MAP = {
    "R": 0,
    "O": 1,
    "Y": 2,
    "G": 3,
    "B": 4,
    "V": 5,
}

REVERSE_WAYPOINT_MAP = {v: k for k, v in WAYPOINT_MAP.items()}


def part1(data: str):
    program = cast(
        list[WaypointKey],
        list(data.split("\n")[0].upper()),
    )
    cursor = WAYPOINT_MAP["R"]
    total_distance = 0
    for step in program:
        next_step = WAYPOINT_MAP[step]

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
    current_waypoint = WAYPOINT_MAP["R"]

    for _ in range(len(WAYPOINT_MAP)):
        current_waypoint_count = program.count(REVERSE_WAYPOINT_MAP[current_waypoint])
        opt_program.extend(
            [REVERSE_WAYPOINT_MAP[current_waypoint]] * current_waypoint_count
        )
        current_waypoint = (current_waypoint - 1) % len(WAYPOINT_MAP)

    out = part1("".join(opt_program))
    return out
