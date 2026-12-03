from typing import Iterable, TypeAlias

Point: TypeAlias = tuple[int, int]
Grid: TypeAlias = list[list[bool]]

def all_cells(grid: Grid) -> Iterable[Point]:
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            yield i, j

def is_square(grid: Grid, step: int, x: int, y: int) -> bool: 
    rows, cols = len(grid), len(grid[0])
    for dx, dy in ((0, 1), (1, 0), (1, 1)):
        nx, ny = x + dx * step, y + dy * step
        if not (0 <= nx < rows and 0 <= ny < cols):
            return False
        if not grid[nx][ny]:
            return False
    return True

#part 01
def find_squares(grid: Grid, x: int, y: int) -> int:
    if not grid[x][y]:
        return 0

    rows, cols = len(grid), len(grid[0])
    steps = min(rows - x, cols - y)
    
    return sum(is_square(grid, step, x, y) for step in range(1, steps))
    
def count_squares(grid: Grid) -> int:
    result = 0 
    for point in all_cells(grid):
        result += find_squares(grid, *point)
    return result

#part 02
def all_trees(grid: Grid) -> Iterable[Point]:
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j]:
                yield i, j

def count_squares_with_rotation(grid: Grid) -> int:
    if not grid or not grid[0]:
        return 0

    tree_list = list(all_trees(grid))
    tree_set = set(tree_list)
    count: int = 0

    for x_0, y_0 in tree_list:
        for tx, ty in tree_list:
            if tx > x_0 and ty > y_0:
                dx = tx - x_0
                dy = ty - y_0
                c3 = (tx - dy, ty + dx)
                c4 = (x_0 - dy, y_0 + dx)
                if c3 in tree_set and c4 in tree_set:
                    count += 1

    return count 

if __name__ == "__main__":
    with open("input.txt", "r") as f:
        grid = [[c == '#' for c in line.strip()] for line in f.readlines()]

    part01 = count_squares(grid)
    part02 = count_squares_with_rotation(grid) + part01
    print(f"Part 01: {part01}")
    print(f"Part 02: {part02}")
