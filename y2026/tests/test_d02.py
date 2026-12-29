from y2026.d02.core import load_input, part1, part2


def test_part1():
    data = load_input(part=1, is_test=True)
    assert part1(data) == 16


def test_part2():
    data = load_input(part=2, is_test=True)
    assert part2(data) == 103
