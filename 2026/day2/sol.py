from typing import Dict

colors: Dict[str, int] = {c: 'roygbv'.index(c) for c in 'roygbv'}

#part 1
def total_distance(program: list[str]) -> int:
    current = 0
    total = 0
    for c in program:
        target = colors[c]
        distance = ((target - current - 1) % 6) + 1

        current = target
        total += distance

    return total

if __name__ == "__main__":
    with open("input.txt", "r") as f:
        program: list[str] = [c for c in f.readline()]

    part1 = total_distance(program)
    print(f"Part 01: {part1}")
