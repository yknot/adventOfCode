test_programs = ["obbvb", "roygbv", "vbgyor", "vvvvvv"]
test_outputs = [16, 11, 30, 35]
order = "roygbv"


def calc_movement(seek: str, idx: int) -> tuple[int, int]:
    seek_idx = order.index(seek)

    if seek_idx > idx:
        move = seek_idx - idx
    else:
        move = len(order) - idx + seek_idx

    idx = seek_idx
    return move, idx


def run_program(prog: str) -> int:
    moves = 0
    idx = 0
    for p in prog:
        move, idx = calc_movement(p, idx)
        moves += move

    return moves


def run_program_longest(prog: str) -> int:
    moves = 0
    idx = 0
    prog_list = list(prog)
    prog_list = sorted(prog_list, key=lambda x: "oygbvr".index(x), reverse=True)

    for p in prog_list:
        move, idx = calc_movement(p, idx)
        moves += move

    return moves


for test_prog, test_out in zip(test_programs, test_outputs):
    assert run_program(test_prog) == test_out

with open("02_input") as f:
    program = f.read().strip()

assert run_program(program) == 3798

test_programs_part2 = ["rybryb", "vrvbvg", "groovyyoyo", "roygbvroygbvroygbv"]
test_outputs_part2 = [32, 33, 55, 103]

for test_prog, test_out in zip(test_programs_part2, test_outputs_part2):
    result = run_program_longest(test_prog)
    assert result == test_out, result

assert run_program_longest(program) == 6313
