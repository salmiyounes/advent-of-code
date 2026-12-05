from typing import Iterable

def make_mul(a: int):
    def mul(s: str) -> str:
        return str(int(s) * a)
    return mul


def make_div(a: int):
    def div(s: str) -> str:
        return str(int(s) // a)
    return div


def make_replace(a: str, b: str):
    def replace(s: str) -> str:
        return str(int(s.replace(a, b)))
    return replace


def oct_op(s: str) -> str:
    return format(int(s), "o")


def bksp(s: str) -> str:
    t = s[:-1]
    return str(int(t)) if t else "0"


BUTTONS = [
    make_replace('0', '9'),
    make_replace('1', '9'),
    *[make_mul(n) for n in [6, 9]],
    make_div(2),
    oct_op,
    bksp
]

def numbers_generator(number: str, presses: int = 0) -> Iterable[int]:
    yield int(number)
    if presses == 3:
        return
    for d in ['6', '3']:
        num = str(int(number + d))
        yield from numbers_generator(num, presses + 1)
    for ops in BUTTONS:
        num = ops(number)
        yield from numbers_generator(num, presses + 1)
    
def count_sum_numbers() -> int:
    return sum(set(numbers_generator('0')))

if __name__ == "__main__":
    part01 = count_sum_numbers()
    print(f"Part 01: {part01}")