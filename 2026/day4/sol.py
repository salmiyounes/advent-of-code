def count_minimum_instruction(bcode: str) -> int:
    size = len(bcode)

    for k in range(1, size + 1):
        pattern: list[None | str] = [None] * k
        possible = True
        for i, c in enumerate(bcode):
            if c == '?':
                continue
            slot = i % k
            if pattern[slot] is None:
                pattern[slot] = c
            elif pattern[slot] != c:
                possible = False
                break
        if possible:
            return k

    return size      

def total_number_of_instructions(bcodes: list[str]) -> int:
    return sum(count_minimum_instruction(bcode) for bcode in bcodes)

if __name__ == "__main__":
    with open("input.txt", "r") as f:
        barcodes: list[str] = [b.strip() for b in f.readlines()]

    part01 = total_number_of_instructions(barcodes)
    part02 = count_minimum_instruction(''.join(barcodes))
    print(f"Part 01: {part01}")
    print(f"Part 02: {part02}")