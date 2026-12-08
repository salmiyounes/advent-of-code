import math

#part 01
def seed_extention(seed: str, left: int, right: int, max_lenght: int) -> str:
    if len(seed) > max_lenght:
        return seed
    return seed_extention(seed + seed[left:right][::-1], left + 1, right + 2, max_lenght)

def password_from_seed(seed: str, start: int, lenght: int) -> str:
    password = seed_extention(seed, 0, 1, start + lenght)
    return "".join(password[i + start - 1] for i in range(0, lenght)) 

#part 02
'''def seed_extention_iterative(seed: str, max_lenght: int) -> str:
    queue = deque([seed])

    left, right = 0, 1
    while queue:
        curr = queue.popleft()
        nxt = curr + curr[left:right][::-1]
        if len(nxt) > max_lenght:
            return nxt
        queue.append(nxt)
        left += 1
        right += 2

def password_from_seed_iterative(seed: str, start: int, lenght: int) -> str:
    password = seed_extention_iterative(seed, start + lenght)
    return "".join(password[i + start - 1] for i in range(0, lenght)) 
'''

def _char_at(seed: str, index: int):
    while (k := index - len(seed)) >= 0:
        j = (math.isqrt(8*k + 1) + 1) // 2
        index = 2*j - 2 - (k - j*(j - 1) // 2)
    return seed[index]

def password_for_part_2(seed: str, start: int, length: int) -> str:
    parts: list[str] = []
    for s in (start, start + 10**14):
        parts.append("".join(map(_char_at, seed, range(s - 1, s - 1 + length))))
    return "".join(parts)


if __name__ == "__main__":
    part01 = password_from_seed("grbnkwpq", 1349, 16)
    part02 = password_for_part_2("grbnkwpq", 1349, 16)
    print(f"Part 01: {part01}")
    print(f"Part 02: {part02}")
