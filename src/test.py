from A_star import A_star_search
from text_grid import get_grid_char, print_grid

# key: grid, value: expected path
tests = {
    ('#######',
    '#T.....',
    '####.##',
    '...#..#',
    'S......'):
    [(0, 4), (1, 3), (2, 3), (3, 4), (4, 3), (4, 2), (3, 1), (2, 1), (1, 1)],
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

