from collections import deque
from typing import TypeAlias, Callable, Iterable

Button: TypeAlias = Callable[[str], str]

DIGITS = ("6", "3")
MAX_PRESSES = 3
MAX_VALUE = 9999


def make_mul(a: int) -> Button:
    return lambda s: str(int(s) * a)


def make_div(a: int) -> Button:
    return lambda s: str(int(s) // a)


def make_append(d: str) -> Button:
    return lambda s: str(int(s + d))


def make_replace(old: str, new: str) -> Button:
    return lambda s: str(int(s.replace(old, new)))


def to_octal(s: str) -> str:
    return format(int(s), "o")


def backspace(s: str) -> str:
    t = s[:-1]
    return str(int(t)) if t else "0"


APPEND_BUTTONS: list[Button] = [make_append(d) for d in DIGITS]

TRANSFORM_BUTTONS: list[Button] = [
    make_replace("0", "9"),
    make_replace("1", "9"),
    make_mul(6),
    make_mul(9),
    make_div(2),
    to_octal,
    backspace,
]

ALL_BUTTONS: list[Button] = APPEND_BUTTONS + TRANSFORM_BUTTONS

#part 01
def numbers_generator(number: str = "0", presses: int = 0) -> Iterable[int]:
    yield int(number)
    if presses == MAX_PRESSES:
        return
    for button in ALL_BUTTONS:
        yield from numbers_generator(button(number), presses + 1)


def count_sum_numbers() -> int:
    return sum(set(numbers_generator()))


#part 02
def numbers_generator_with_memory_limitation(start: str = "0") -> Iterable[int]:
    queue = deque([start])
    visited: set[int] = {int(start)}

    while queue:
        current = queue.popleft()
        for button in ALL_BUTTONS:
            value = int(button(current))
            if 0 <= value <= MAX_VALUE and value not in visited:
                visited.add(value)
                queue.append(str(value))
                yield value


def count_sum_numbers_with_memory_limitation() -> int:
    return sum(numbers_generator_with_memory_limitation())


if __name__ == "__main__":
    part01 = count_sum_numbers()
    part02 = count_sum_numbers_with_memory_limitation()
    print(f"Part 01: {part01}")
    print(f"Part 02: {part02}")