import pygame

class Renderer:
    def __init__(self, grid, cell_size=20):
        self.grid = grid
        self.cell_size = cell_size
        self.width = grid.width * cell_size
        self.height = grid.height * cell_size
        
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("PCB Auto-Router - A* Search")
        
        # Refined Color Palette
        self.BG_COLOR = (30, 30, 30)          # Dark grey base
        self.GRID_COLOR = (50, 50, 50)        # Lighter grey lines
        self.OBSTACLE_COLOR = (200, 50, 50)   # Red keep-out zones
        self.PAD_COLOR = (50, 200, 50)        # Green start/end points
        self.TRACE_COLOR = (50, 150, 255)     # Blue final path
        self.VISITED_COLOR = (70, 70, 90)     # Faint purple/grey for the search space

    def draw(self, net=None):
        self.screen.fill(self.BG_COLOR)

        # 1. Draw Grid, Obstacles, and Visited Nodes (The Search Space)
        for x in range(self.grid.width):
            for y in range(self.grid.height):
                node = self.grid.get_node(x, y)
                rect = pygame.Rect(x * self.cell_size, y * self.cell_size, self.cell_size, self.cell_size)
                
                # Fill logic based on node state
                if node.is_obstacle:
                    pygame.draw.rect(self.screen, self.OBSTACLE_COLOR, rect)
                elif node.visited:
                    pygame.draw.rect(self.screen, self.VISITED_COLOR, rect)
                    
                # Draw grid lines over the fills
                pygame.draw.rect(self.screen, self.GRID_COLOR, rect, 1)

        # 2. Draw the final routed path (overwrites visited color)
        if net and net.path:
            for node in net.path:
                rect = pygame.Rect(node.x * self.cell_size, node.y * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(self.screen, self.TRACE_COLOR, rect)
                pygame.draw.rect(self.screen, self.GRID_COLOR, rect, 1)

        # 3. Draw Start and End Pads
        if net:
            start_rect = pygame.Rect(net.start_node.x * self.cell_size, net.start_node.y * self.cell_size, self.cell_size, self.cell_size)
            end_rect = pygame.Rect(net.end_node.x * self.cell_size, net.end_node.y * self.cell_size, self.cell_size, self.cell_size)
            pygame.draw.rect(self.screen, self.PAD_COLOR, start_rect)
            pygame.draw.rect(self.screen, self.PAD_COLOR, end_rect)
            pygame.draw.rect(self.screen, self.GRID_COLOR, start_rect, 1)
            pygame.draw.rect(self.screen, self.GRID_COLOR, end_rect, 1)

        pygame.display.flip()