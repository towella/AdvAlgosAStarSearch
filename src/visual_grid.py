# handle error if no pygame module found
access_pygame = True
try:
    import pygame
except:
    access_pygame = False

import time
import sys
from text_grid import generate_grid, get_grid_char
from A_star import A_star_search

def visual_grid_search() -> None:
    if not access_pygame:
        print("You do not have pygame installed. Please create a virtual environment and install pygame. See README for instructions.")
    else:
        print("Pygame found. Creating window...")
        create_window_and_main_loop()

def create_window_and_main_loop() -> None:
    # General setup
    pygame.init()
    clock = pygame.time.Clock()

    screen_width = 200
    screen_height = 100
    scaling_factor = 2
    fps_cap = 60
    cell_size = 10

    # window setup
    window = pygame.display.set_mode((int(screen_width * scaling_factor), int(screen_height * scaling_factor)), pygame.RESIZABLE | pygame.DOUBLEBUF | pygame.SCALED, vsync=True)
    screen = pygame.Surface((screen_width, screen_height))  # the display surface, re-scaled and blit to the window in main loop
    pygame.display.set_caption('A* Search Demo | Andrew Towell, Adv Algos')

    searcher = VisualSearch(screen, screen_width, screen_height, cell_size)

    # Main loop
    click = False
    r_click = False
    run = True
    while run:
        # x and y mouse pos
        mx, my = pygame.mouse.get_pos()
        # adjust to screen scaling factor
        mx /= scaling_factor
        my /= scaling_factor

        # -- INPUT --
        click = False
        r_click = False
        for event in pygame.event.get():
            # Quit events
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            # Keyboard events
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    run = False
                    pygame.quit()
                    sys.exit()
            # Mouse events
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    click = True
                elif event.button == 2 or event.button == 3:
                    r_click = True

        # -- Update --
        screen.fill((200, 200, 200))  # fill background with colour
        
        searcher.update((mx, my), click, r_click)

        # -- Render --
        searcher.draw((mx, my))

        window.blit(pygame.transform.scale(screen, window.get_rect().size), (0, 0))  # scale screen to window
        pygame.display.update()
        clock.tick(fps_cap)

# class for handling the visual search grid, path and use of A*
class VisualSearch:
    def __init__(self, screen:pygame.Surface, width:int, height:int, cell_size:int):
        self.screen_surface = screen
        self.width = width
        self.height = height
        self.cell_size = cell_size
        self.grid = generate_grid(width//cell_size, height//cell_size)
        self.start = get_grid_char(self.grid, 'S')
        self.path = []

    # converts the coordinates of the mouse on the screen into coordinates on the grid
    def mouse_cell(self, mouse_pos: tuple[int, int]) -> tuple[int, int]:
        return (int(mouse_pos[0] / self.cell_size), 
                int(mouse_pos[1] / self.cell_size))

    def update(self, mouse_pos:tuple[int, int], mouse_clicked:bool, right_clicked:bool):
        mouse_cell = self.mouse_cell(mouse_pos)
        # set new start point and clear cell on grid
        if right_clicked:
            self.start = mouse_cell
        # toggle cell as wall/blank by string slicing
        elif mouse_clicked:
            new_cell_value = ' ' if self.grid[mouse_cell[1]][mouse_cell[0]] == '⎕' else '⎕'
            self.grid[mouse_cell[1]] = self.grid[mouse_cell[1]][:mouse_cell[0]] + new_cell_value + self.grid[mouse_cell[1]][mouse_cell[0]+1:]
        self.path = A_star_search(self.grid, self.start, mouse_cell)

    def draw(self, mouse_pos:tuple[int, int]):
        mouse_cell = self.mouse_cell(mouse_pos)

        # draw rects
        rect = pygame.Rect(0, 0, self.cell_size, self.cell_size)
        # draw path
        for point in self.path:
            rect.x = point[0] * self.cell_size
            rect.y = point[1] * self.cell_size
            pygame.draw.rect(self.screen_surface, 'orange', rect)
        # draw rects for certain types of cell
        for y in range(len(self.grid)):
            for x in range(len(self.grid[0])):
                rect.x = x * self.cell_size
                rect.y = y * self.cell_size
                if (x, y) == self.start:
                    pygame.draw.rect(self.screen_surface, 'green', rect)
                elif (x, y) == mouse_cell:
                    pygame.draw.rect(self.screen_surface, 'red', rect)
                elif self.grid[y][x] == '⎕':
                    pygame.draw.rect(self.screen_surface, 'black', rect)

        # draw grid lines
        grid_line_width = 1
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen_surface, 'black', (0, y), (self.width, y), grid_line_width)
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen_surface, 'black', (x, 0), (x, self.height), grid_line_width)