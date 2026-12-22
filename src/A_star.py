import math
import heapq
# import random

# Takes a grid, start cell and target cell. Finds approximate shortest path and returns path of points
def A_star_search(grid:list[str], start: tuple[int, int], target: tuple[int, int]) -> list[tuple[int, int]]:
    '''
    G Cost: Move cost from starting node
        Dynamic programming approach: G = parent.g + move from parent
    H Cost (heuristic): Straight line distance from end node not regarding grid lines, estimating move cost to target
        Manhattan Distance: Absolute difference in x coordinates and y coordinates summed (good for only cardinal movement)
        Diagonal Distance: Maximum of the differences calculated for manhattan (good for 8 directional movement)
        Euclidean Distance (chosen):  Distance using distance formula (good for any directional movement)

    F Cost: G + H

    Create open and closed lists
    Open contains start node

    While open not empty
        Find node with smallest F in open (called q)
        Pop q from open
        Create q's neighbour nodes and set their parents to q (for traceback of path)
        For each neighbour
            If neighbour is target, halt and traceback path by parents to start
            Compute G, H and F for neighbour
                G = q.g + distance(neighbour, q)   diagonal move = 1.4, cardinal move = 1
                H = straight line distance
                F = G + H
            Check neighbour is not overlapping another node in open or closed with lower F, if it is, skip
            Add neighbour to open
        Move q to closed
    '''
    # neighbours includes cardinal and diagonal neighbour offsets
    neighbours = [(1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]
    
    # use min-heap for open. Allows fast access to smallest F node
    open = [PathNode(start, 0, target, None)]
    heapq.heapify(open)
    
    # use hash map for closed. Allows fast checking if cell is open or closed (requires memory trade off)
    closed = {}
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            closed[(x, y)] = False

    while open:
        q: PathNode = heapq.heappop(open)
        for offset in neighbours:
            # create neighbour

            pos = (q.x() + offset[0], q.y() + offset[1])
            # skip neighbour if not within grid or is a wall in the grid
            if not coordinate_in_grid(grid, pos) or grid[pos[1]][pos[0]] == '⎕':
                continue

            g = q.get_g()
            # add g movement depending on cardinal or diagonal move
            g += 1.41 if abs(offset[0]) + abs(offset[1]) == 2 else 1
            n = PathNode(pos, g, target, q)

            # return if target found
            if target == n.get_pos():
                return trace_path(n)
            # check open and closed for duplicates then add n to open
            else:
                found = False
                # no looping required (which is why we do it first)!
                if closed[n.get_pos()]:
                    found = True
                else:
                    for node in open:
                        if node.get_pos() == n.get_pos():
                            found = True
                            break
                if not found:
                    heapq.heappush(open, n)
        closed[q.get_pos()] = True
    return [] # no path is possible


def coordinate_in_grid(grid:list[str], point:tuple[int, int]) -> bool:
    return 0 <= point[0] < len(grid[0]) and 0 <= point[1] < len(grid)

# traces the final path from the target back to the start via the parents of each node
def trace_path(path_end: PathNode) -> list[tuple[int, int]]:
    path: list[tuple[int, int]] = [path_end.get_pos()]
    while path_end.get_parent() != None:
        path.append(path_end.get_parent().get_pos())
        path_end = path_end.get_parent()
    path.reverse() # path[0] is now start
    return path

class PathNode:
    def __init__(self, pos: tuple[int, int], g_cost: int, target:tuple[int, int], parent:None|PathNode):
        # position
        self._pos = pos

        # parents and children
        self._parent = parent
        self._children = []

        # calculate node costs
        self._g = g_cost
        self._h = self._get_distance(target)
        self._f = self._g + self._h # + random.randint(-50, 50)   # We can do cool stuff adding random numbers to the F value...

    # less than used for comparisons by min-heap to sort by F
    # https://stackoverflow.com/questions/3954530/how-to-make-heapq-evaluate-the-heap-off-of-a-specific-attribute
    def __lt__(self, other):
        return self._f < other._f

    def _get_distance(self, point: tuple[int, int]):
        x = point[0] - self._pos[0]
        y = point[1] - self._pos[1]
        return math.sqrt(x**2 + y**2)

    def get_pos(self):
        return self._pos

    def x(self):
        return self._pos[0]

    def y(self):
        return self._pos[1]

    def get_g(self):
        return self._g

    def get_h(self):
        return self._h

    def get_f(self):
        return self._f

    def get_parent(self):
        return self._parent

    def get_children(self):
        return self._children

    def add_child(self, node: PathNode):
        self._children.append(node)