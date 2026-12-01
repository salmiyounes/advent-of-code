from typing import Iterable, Callable
from collections import Counter

def ranked_by_count(crates: list[int], reverse: bool = False) -> list[int]:
    return sorted(set(crates), key=Counter(crates).get, reverse=reverse)

#part 01
def mots_commone(crates: list[int]) -> list[int]:
    return ranked_by_count(crates, True)
#part 02
def least_commone(crates: list[int]) -> list[int]:
    return ranked_by_count(crates)

def multiply_3_ids(crates: list[int], func: Callable[[list[int]], list[int]]) -> int:
    def _multiply(data: Iterable[int]) -> int:
        res = 1
        it = iter(data)
        while (num := next(it, None)) is not None:
            res *= num
        return res
    return _multiply(func(crates)[:3])

if __name__ == "__main__":
    with open("input.txt", 'r') as f:
        data: list[int] = list(map(int, f.readlines()))
    part1 = multiply_3_ids(data, mots_commone)
    part2 = multiply_3_ids(data, least_commone)
    print(f"Part 01: {part1}")
    print(f"Part 02: {part2}")