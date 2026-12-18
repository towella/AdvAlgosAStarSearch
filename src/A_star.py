import math

# Takes a grid, start cell and target cell. Finds approximate shortest path and returns path of points
def A_Star_Search(grid:list[str], start: tuple[int, int], target: tuple[int, int]) -> list[tuple[int, int]]:
    '''
    G Cost: Move cost from starting node
        Dynamic programming approach: G = parent.g + move from parent
    H Cost (heuristic): Straight line distance from end node not regarding grid lines, estimating move cost to target
        Manhattan Distance: Absolute difference in x coordinates and y coordinates summed (good for only cardinal movement)
        Diagonal Distance: Maximum of the differences calculated for manhattan (good for 8 directional movement)
        Euclidean Distance (chosen):  Distance using distance formula (good for any directional movement)

    F Cost: G + H

    Create open and closed lists
    Closed contains start node with F = 0

    While open not empty
        Find node with smallest F in open (called q)
        Pop q from open
        Create q's neighbour nodes and set their parents to q (for traceback of path)
        For each neighbour
            If neighbour is target, halt and traceback path by parents to start
            Compute G, H and F for neighbour
                G = q.g + distance(neighbour, q)   diagonal move = 1.4 * 10 = 14, cardinal move = 1 * 10 = 10
                H = straight line distance
                F = G + H
            Check neighbour is not overlapping another node in open or closed with lower F, if it is, skip
            Add neighbour to open
        Move q to closed
    '''
    # neighbours includes cardinal and diagonal neighbour offsets
    cardinal_neighbours = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    diagonal_neighbours = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    open = []
    closed = []

    return ['']


class PathNode:
    def __init__(self, pos: tuple[int, int], g_cost: int, parent:None|PathNode=None):
        pass