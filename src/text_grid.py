import random
from A_star import A_star_search

def text_grid_search() -> None:
    grid = []
    repeat = ''

    while repeat not in ["no", 'n']:
        grid = generate_grid()

        # call A* search on given grid
        start = get_grid_char(grid, 'S')
        target = get_grid_char(grid, 'T')
        path = A_star_search(grid, start, target)
        print_grid(grid, path)

        repeat = input("Generate another? (Y/n) ").lower()

# creates a randomly generated grid with walls, a start and a target
def generate_grid(width:int=20, height:int=20) -> list[str]:
    start = (0, 0)
    target = (0, 0)
    while start == target:
        start = (random.randint(0, width-1), random.randint(0, height-1))
        target = (random.randint(0, width-1), random.randint(0, height-1))
    
    grid = []
    for y in range(height):
        row = ""
        for x in range(width):
            if (x, y) == start:
                row += 'S'
            elif (x, y) == target:
                row += 'T'
            else:
                row += '⎕' if random.randint(1, 10) <= 3 else ' '
        grid.append(row)
    return grid

# prints the grid line by line indicating the path if given
def print_grid(grid:list[str], path:list[tuple[int, int]]=[]) -> None:
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            # prevent overwriting start and end locations
            if (x, y) in path and grid[y][x] not in "ST":
                print('x', end='')
            else:
                print(grid[y][x], end='')
        print()
    print()

# finds the first appearance of a character in the grid
def get_grid_char(grid:list[str], char:str) -> tuple[int, int]:
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == char:
                return (x, y)
    raise ValueError(f"No '{char}' position provided in grid")