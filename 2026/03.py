from dataclasses import dataclass
from itertools import combinations

test_maps = [
    """#..#
.##.
.##.
#..#""",
    """#...#
.....
..#.#
.....
#.#.#""",
    """#...#..
.......
..#...#
.......
#...#..
.......
..#...#""",
    """.##..
.##.#
.....
#.##.
..##.""",
    """#.#.#
.....
#.#.#
.....
#.#.#""",
    """#####
#####
#####
#####
#####""",
]

test_maps = [m.split() for m in test_maps]
test_results = [2, 2, 2, 2, 5, 30]

test_rotated_maps = [
    """#...#
.....
.....
.....
#...#""",
    """.#...
....#
.....
#....
...#.""",
    """..#..
.....
#...#
.....
..#..""",
    """....#..
.......
#......
.......
......#
.......
..#....""",
    """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""",
    """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""",
    """#.###
.##.#
##.##
.#.#.
.##.#""",
    """#######
#######
#######
#######
#######
#######
#######""",
]

test_rotated_maps = [m.split() for m in test_rotated_maps]
test_rotated_results = [1, 1, 1, 1, 6, 6, 5, 196]


@dataclass(frozen=True)
class Coord:
    x: int
    y: int


def extract_coords(m: list[str]) -> set[Coord]:
    coords = []
    for i, line in enumerate(m):
        for j, elem in enumerate(line):
            if elem == "#":
                coords.append(Coord(i, j))

    return set(coords)


def check_square(coords: set[Coord], size: int, start: Coord, rot: int = 0) -> bool:
    # check bottom left and bottom right
    if (
        Coord(start.x + size, start.y - rot) in coords
        and Coord(start.x + rot + size, start.y + size - rot) in coords
    ):
        return True
    return False


def count_squares(m: list[str], rotated: bool = False) -> int:
    coords = extract_coords(m)
    total = 0
    for top_left, top_right in combinations(coords, 2):
        if not rotated and top_left.x != top_right.x:
            continue

        # ensure we have the correct top left and right
        if top_left.y > top_right.y:
            top_left, top_right = top_right, top_left

        # in the rotated case skip if we have bottom right and top right
        if top_left.x > top_right.x or top_left.y == top_right.y:
            continue

        if check_square(
            coords, top_right.y - top_left.y, top_left, top_right.x - top_left.x
        ):
            total += 1

    return total


for test_map, test_result in zip(test_maps, test_results):
    result = count_squares(test_map)
    assert result == test_result, result

with open("03_input") as f:
    input_map = f.read().split()
assert count_squares(input_map) == 292

for test_map, test_result in zip(test_rotated_maps, test_rotated_results):
    result = count_squares(test_map, rotated=True)
    assert result == test_result, result
assert count_squares(input_map, rotated=True) == 1021
