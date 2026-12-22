from text_grid import text_grid_search
from visual_grid import visual_grid_search
from test import run_tests

print("\nThis project offers a text based grid and a visual grid for searching.")
print("Choose your grid type (v = visual, t = text, e = run tests)")
cmd = input("> ").lower()

# menu options
if cmd in ['v', "visual"]:
    print("Visual selected...")
    visual_grid_search()
elif cmd == 'e' or "test" in cmd:
    print("Running tests...\n")
    run_tests()
else:
    print("Text selected...\n")
    text_grid_search()