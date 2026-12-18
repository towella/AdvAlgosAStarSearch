access_pygame = True
try:
    import pygame
except:
    access_pygame = False

import time
import sys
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

    screen_width = 500
    screen_height = 300
    scaling_factor = 2
    fps_cap = 60
    cell_size = 10

    window = pygame.display.set_mode((int(screen_width * scaling_factor), int(screen_height * scaling_factor)), pygame.RESIZABLE | pygame.DOUBLEBUF | pygame.SCALED, vsync=True)
    screen = pygame.Surface((screen_width, screen_height))  # the display surface, re-scaled and blit to the window in main loop
    pygame.display.set_caption('A* Search Demo | Andrew Towell, Adv Algos')

    searcher = VisualSearch(screen, screen_width, screen_height, cell_size)

    click = False
    run = True
    while run:
        # x and y mouse pos
        mx, my = pygame.mouse.get_pos()

        # -- INPUT --
        click = False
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

        # -- Update --
        screen.fill((200, 200, 200))  # fill background with colour
        
        searcher.update((mx, my), click)

        # -- Render --
        searcher.draw()

        window.blit(pygame.transform.scale(screen, window.get_rect().size), (0, 0))  # scale screen to window
        pygame.display.update()
        clock.tick(fps_cap)
class VisualSearch:
    def __init__(self, screen:pygame.Surface, width:int, height:int, cell_size:int):
        self.screen = screen
        self.width = width
        self.height = height
        self.cell_size = cell_size

    def update(self, mouse_pos:tuple[int, int], mouse_clicked:bool):
        pass

    def draw(self):
        pass