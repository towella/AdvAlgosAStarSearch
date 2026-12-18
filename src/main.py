from A_star import A_Star_Search

grid = [
    '#######',
    '#T.....',
    '####.##',
    '...#..#',
    'S......']


# prints the grid line by line indicating the path if given
def print_grid(grid:list[str], path:list[tuple[int, int]]=[]):
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if (x, y) in path:
                print('x', end='')
            else:
                print(grid[y][x], end='')
        print()
    print()

# finds the first appearance of a character in the grid
def get_grid_point(grid:list[str], char:str):
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == char:
                return (x, y)
    raise ValueError(f"No '{char}' position provided in grid")

# call A* search on given grid
print_grid(grid)
start = get_grid_point(grid, 'S')
target = get_grid_point(grid, 'T')
path = A_Star_Search(grid, start, target)
print_grid(grid, path)