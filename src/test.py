from A_star import A_star_search
from text_grid import get_grid_char, print_grid

# key: grid, value: expected path
tests = {

    # -- TEST A PATH FOUND --

    # Simple block
    ('                    ', 
     '                    ', 
     '                    ', 
     '                    ', 
     '         ⎕          ', 
     '    S   ⎕⎕⎕    T    ', 
     '         ⎕          ', 
     '                    ', 
     '                    ', 
     '                    '):
    [(4, 5), (5, 5), (6, 5), (7, 5), (8, 6), (9, 7), (10, 7), (11, 7), (12, 6), (13, 6), (14, 5), (15, 5)],

    # Simple bend around wall
    ('⎕⎕⎕⎕⎕⎕⎕',
     '⎕T.....',
     '⎕⎕⎕⎕.⎕⎕',
     '...⎕..⎕',
     'S......'):
    [(0, 4), (1, 3), (2, 3), (3, 4), (4, 3), (4, 2), (3, 1), (2, 1), (1, 1)],

    # Bend around multiple walls and through diagonal space
    ('T⎕ ⎕⎕  ⎕      ⎕ ⎕⎕⎕ ', 
     ' ⎕  ⎕         ⎕⎕    ', 
     ' ⎕    ⎕⎕⎕⎕⎕⎕⎕ ⎕  ⎕⎕⎕', 
     ' ⎕⎕⎕  ⎕⎕⎕⎕⎕⎕⎕ ⎕⎕⎕   ', 
     '  ⎕⎕  ⎕⎕⎕⎕⎕⎕⎕ ⎕⎕  S ', 
     '  ⎕    ⎕⎕⎕⎕⎕  ⎕     ', 
     ' ⎕⎕⎕⎕   ⎕⎕⎕  ⎕      ', 
     ' ⎕⎕     ⎕⎕⎕  ⎕    ⎕⎕', 
     '        ⎕⎕⎕  ⎕ ⎕⎕⎕  ', 
     '⎕⎕⎕     ⎕⎕⎕  ⎕⎕⎕  ⎕ '):
    [(18, 4), (17, 4), (16, 4), (15, 5), (14, 6), (13, 5), (13, 4), (13, 3), (13, 2), (12, 1), (11, 1), (10, 1), (9, 1), (8, 1), (7, 1), (6, 1), (5, 2), (4, 3), (4, 4), (4, 5), (5, 6), (4, 7), (3, 7), (2, 8), (1, 8), (0, 7), (0, 6), (0, 5), (0, 4), (0, 3), (0, 2), (0, 1), (0, 0)],

    # Test direct pathing on straight with no walls
    ('                    ', 
     '                    ', 
     '                    ', 
     '                    ', 
     '   S           T    ', 
     '                    ', 
     '                    ', 
     '                    ', 
     '                    ', 
     '                    '):
    [(3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (8, 4), (9, 4), (10, 4), (11, 4), (12, 4), (13, 4), (14, 4), (15, 4)],

    # Test direct pathing on diagonals with no walls
    ('                    ', 
     '    S               ', 
     '                    ', 
     '                    ', 
     '                    ', 
     '                    ', 
     '                    ', 
     '                    ', 
     '               T    ', 
     '                    '):
    [(4, 1), (5, 2), (6, 3), (7, 4), (8, 5), (9, 5), (10, 6), (11, 6), (12, 7), (13, 7), (14, 8), (15, 8)],

    # Testing cardinal movement
    # (including moving away from the target when there is no other option)
    ('                    ', 
     '                    ', 
     '                    ', 
     ' ⎕⎕⎕⎕⎕⎕        ⎕⎕⎕  ', 
     ' ⎕   S⎕        ⎕T⎕  ', 
     ' ⎕ ⎕⎕⎕⎕        ⎕ ⎕  ', 
     ' ⎕ ⎕           ⎕ ⎕  ', 
     ' ⎕ ⎕⎕⎕⎕⎕⎕⎕⎕⎕⎕⎕⎕⎕ ⎕  ', 
     ' ⎕               ⎕  ', 
     ' ⎕⎕⎕⎕⎕⎕⎕⎕⎕⎕⎕⎕⎕⎕⎕⎕⎕  '):
    [(5, 4), (4, 4), (3, 4), (2, 5), (2, 6), (2, 7), (3, 8), (4, 8), (5, 8), (6, 8), (7, 8), (8, 8), (9, 8), (10, 8), (11, 8), (12, 8), (13, 8), (14, 8), (15, 8), (16, 7), (16, 6), (16, 5), (16, 4)],

    # Testing diagonal movement
    # (including moving away from target when there is no other option)
    ('   ⎕⎕⎕       ⎕⎕⎕    ', 
     '  ⎕⎕S⎕       ⎕T⎕⎕   ', 
     ' ⎕⎕ ⎕⎕       ⎕⎕ ⎕⎕  ', 
     '⎕⎕ ⎕⎕   ⎕⎕⎕   ⎕⎕ ⎕⎕ ', 
     '⎕ ⎕⎕   ⎕⎕ ⎕⎕   ⎕⎕ ⎕ ', 
     '⎕⎕ ⎕⎕ ⎕⎕ ⎕ ⎕⎕ ⎕⎕ ⎕⎕ ', 
     ' ⎕⎕ ⎕⎕⎕ ⎕⎕⎕ ⎕⎕⎕ ⎕⎕  ', 
     '  ⎕⎕ ⎕ ⎕⎕ ⎕⎕ ⎕ ⎕⎕   ', 
     '   ⎕⎕ ⎕⎕   ⎕⎕ ⎕⎕    ', 
     '    ⎕⎕⎕     ⎕⎕⎕     '):
    [(4, 1), (3, 2), (2, 3), (1, 4), (2, 5), (3, 6), (4, 7), (5, 8), (6, 7), (7, 6), (8, 5), (9, 4), (10, 5), (11, 6), (12, 7), (13, 8), (14, 7), (15, 6), (16, 5), (17, 4), (16, 3), (15, 2), (14, 1)],

    # -- TEST HANDLE WHEN NO POSSIBLE PATH --

    # Testing no path (start surrounded)
    ('                    ', 
     '                    ', 
     '                    ', 
     '  ⎕⎕⎕               ', 
     '  ⎕S⎕          T    ', 
     '  ⎕⎕⎕               ', 
     '                    ', 
     '                    ', 
     '                    ', 
     '                    '):
    [],

    # Testing no path (target surrounded)
    ('                    ', 
     '                    ', 
     '                    ', 
     '              ⎕⎕⎕   ', 
     '   S          ⎕T⎕   ', 
     '              ⎕⎕⎕   ', 
     '                    ', 
     '                    ', 
     '                    ', 
     '                    '):
    [],

    # Testing no path (both blocked)
    ('         ⎕          ', 
     '         ⎕          ', 
     '         ⎕          ', 
     '         ⎕          ', 
     '   S     ⎕     T    ', 
     '         ⎕          ', 
     '         ⎕          ', 
     '         ⎕          ', 
     '         ⎕          ', 
     '         ⎕          '):
    [],

    # -- TEST CHOOSE SHORTEST PATH --

    # Prefer straight lines over diagonals (i.e test diagonals are weighted higher than straight lines)
    ('          ⎕⎕ ⎕⎕     ', 
     '         ⎕⎕ ⎕ ⎕⎕    ', 
     '        ⎕⎕ ⎕⎕⎕ ⎕⎕   ', 
     ' ⎕⎕⎕⎕⎕⎕⎕⎕ ⎕⎕⎕⎕⎕ ⎕⎕  ', 
     ' ⎕S      ⎕⎕⎕⎕⎕⎕⎕T⎕  ', 
     ' ⎕⎕⎕⎕⎕⎕⎕⎕       ⎕⎕  ', 
     '        ⎕⎕⎕⎕⎕⎕⎕⎕⎕⎕  ', 
     '                    ', 
     '                    ', 
     '                    '):
    [(2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (8, 4), (9, 5), (10, 5), (11, 5), (12, 5), (13, 5), (14, 5), (15, 5), (16, 4)],

    # Shortest path around a bend
    ('                    ', 
     '         ⎕⎕⎕⎕       ', 
     '       ⎕⎕⎕  ⎕⎕⎕     ', 
     '     ⎕⎕⎕      ⎕⎕⎕   ', 
     '   ⎕⎕⎕          ⎕⎕⎕ ', 
     ' ⎕⎕⎕              ⎕ ', 
     ' ⎕        ⎕⎕      ⎕ ', 
     ' ⎕      ⎕⎕⎕⎕⎕⎕    ⎕ ', 
     ' ⎕S   ⎕⎕⎕    ⎕⎕⎕ T⎕ ', 
     ' ⎕⎕⎕⎕⎕⎕⎕       ⎕⎕⎕⎕ '):
    [(2, 8), (3, 8), (4, 8), (5, 8), (6, 7), (7, 7), (8, 6), (9, 6), (10, 5), (11, 5), (12, 6), (13, 6), (14, 7), (15, 7), (16, 8), (17, 8)],

    # Shortest path around two bends
    ('                 ⎕⎕⎕', 
     '      ⎕⎕⎕⎕      ⎕⎕T⎕', 
     '     ⎕⎕  ⎕⎕    ⎕⎕  ⎕', 
     '    ⎕⎕    ⎕⎕  ⎕⎕   ⎕', 
     '   ⎕⎕      ⎕⎕⎕⎕   ⎕⎕', 
     '  ⎕⎕   ⎕⎕   ⎕⎕   ⎕⎕ ', 
     ' ⎕⎕   ⎕⎕⎕⎕      ⎕⎕  ', 
     ' ⎕   ⎕⎕  ⎕⎕    ⎕⎕   ', 
     ' ⎕S ⎕⎕    ⎕⎕  ⎕⎕    ', 
     ' ⎕⎕⎕⎕      ⎕⎕⎕⎕     '):
    [(2, 8), (3, 8), (4, 7), (5, 6), (6, 5), (7, 4), (8, 4), (9, 4), (10, 4), (11, 5), (12, 6), (13, 6), (14, 5), (15, 4), (16, 3), (17, 2), (18, 1)],

    # Approximate shortest path
    # (Due to how the use of the F value works, this maze should NOT return 
    # the optimal path and instead use some diagonals rather than straight lines in the output)
    ('⎕⎕⎕⎕⎕⎕⎕             ', 
     '⎕S    ⎕⎕            ', 
     '⎕⎕⎕  ⎕ ⎕⎕           ', 
     '  ⎕⎕⎕⎕⎕ ⎕⎕          ', 
     '      ⎕⎕ ⎕⎕⎕⎕⎕      ', 
     '       ⎕⎕    ⎕⎕⎕⎕⎕⎕⎕', 
     '        ⎕⎕⎕⎕⎕     ⎕⎕', 
     '            ⎕⎕⎕  ⎕ ⎕', 
     '              ⎕⎕⎕⎕⎕ ', 
     '                  ⎕T'):
    [(1, 1), (2, 1), (3, 2), (4, 2), (5, 1), (6, 2), (7, 3), (8, 4), (9, 5), (10, 5), (11, 5), (12, 5), (13, 6), (14, 6), (15, 7), (16, 7), (17, 6), (18, 7), (19, 8), (19, 9)],

    # Test walls with no influence on the path
    ('   ⎕⎕      ⎕⎕  ⎕ ⎕ ⎕', 
     ' ⎕⎕⎕  ⎕    T ⎕      ', 
     ' ⎕ ⎕             ⎕⎕⎕', 
     ' ⎕ ⎕            ⎕   ', 
     ' ⎕ ⎕S          ⎕⎕ ⎕ ', 
     ' ⎕  ⎕⎕            ⎕ ', 
     ' ⎕           ⎕⎕⎕  ⎕⎕', 
     ' ⎕       ⎕   ⎕⎕⎕   ⎕', 
     ' ⎕      ⎕ ⎕ ⎕⎕⎕     ', 
     ' ⎕        ⎕⎕⎕ ⎕⎕   ⎕'):
     [(4, 4), (5, 4), (6, 3), (7, 3), (8, 2), (9, 2), (10, 1), (11, 1)],
}

def run_tests():
    summary = []

    print("-- Failed Tests --")
    for key in tests.keys():
        # run test and record result
        test_grid = list(key)
        start = get_grid_char(test_grid, 'S')
        target = get_grid_char(test_grid, 'T')
        path = A_star_search(test_grid, start, target)
        summary.append(path == tests[key])

        # print details of failed test for debug
        if path != tests[key]:
            print("------------------", end="\n\n")
            print(f"Test {len(summary)}:")
            print("Input")
            print_grid(test_grid)
            print("Output (grid for visual reference)")
            print(path)
            print_grid(test_grid, path)
            print("Expected output (grid for visual reference)")
            print(tests[key])
            print_grid(test_grid, tests[key])
    if False not in summary:
        print("All tests PASSED! :)")

    # summary of all test results
    print("-- Summary --")
    for i, v in enumerate(summary):
        print(f"Test {i+1}: {'Passed' if v else 'FAILED'}")
    print()

