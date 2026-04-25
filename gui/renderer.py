import pygame
import sys

class Renderer:
    def __init__(self, grid, cell_size=20):
        self.grid = grid
        self.cell_size = cell_size
        self.width = grid.width * cell_size
        self.height = grid.height * cell_size
        
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("PCB Auto-Router - Level 1")
        
        # Colors
        self.BG_COLOR = (30, 30, 30)
        self.GRID_COLOR = (50, 50, 50)
        self.OBSTACLE_COLOR = (200, 50, 50)
        self.PAD_COLOR = (50, 200, 50)
        self.TRACE_COLOR = (50, 150, 255)

    def draw(self, net=None):
        self.screen.fill(self.BG_COLOR)

        # Draw Grid and Obstacles
        for x in range(self.grid.width):
            for y in range(self.grid.height):
                rect = pygame.Rect(x * self.cell_size, y * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(self.screen, self.GRID_COLOR, rect, 1) # Grid lines
                
                if self.grid.get_node(x, y).is_obstacle:
                    pygame.draw.rect(self.screen, self.OBSTACLE_COLOR, rect)

        # Draw the routed path
        if net and net.path:
            for node in net.path:
                rect = pygame.Rect(node.x * self.cell_size, node.y * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(self.screen, self.TRACE_COLOR, rect)

        # Draw Start and End Pads over the path
        if net:
            start_rect = pygame.Rect(net.start_node.x * self.cell_size, net.start_node.y * self.cell_size, self.cell_size, self.cell_size)
            end_rect = pygame.Rect(net.end_node.x * self.cell_size, net.end_node.y * self.cell_size, self.cell_size, self.cell_size)
            pygame.draw.rect(self.screen, self.PAD_COLOR, start_rect)
            pygame.draw.rect(self.screen, self.PAD_COLOR, end_rect)

        pygame.display.flip()

    def wait_for_exit(self):
        """Keeps the window open until the user closes it."""
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
        pygame.quit()
        sys.exit()