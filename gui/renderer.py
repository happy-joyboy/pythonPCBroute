import pygame

class Renderer:
    def __init__(self, grid, cell_size=20):
        self.grid = grid
        self.cell_size = cell_size
        self.width = grid.width * cell_size
        self.height = grid.height * cell_size
        
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("PCB Auto-Router - Multi-Net Sequential")
        
        # Base Colors
        self.BG_COLOR = (30, 30, 30)
        self.GRID_COLOR = (50, 50, 50)
        self.OBSTACLE_COLOR = (200, 50, 50)   # Static chips
        self.VISITED_COLOR = (70, 70, 90)     # Search space
        self.PAD_BORDER = (255, 255, 255)     # White border to make pads pop

    def draw(self, nets):
        """Now accepts a LIST of nets to draw them all simultaneously."""
        self.screen.fill(self.BG_COLOR)

        # 1. Draw Grid, Obstacles, and Visited Nodes
        for x in range(self.grid.width):
            for y in range(self.grid.height):
                node = self.grid.get_node(x, y)
                rect = pygame.Rect(x * self.cell_size, y * self.cell_size, self.cell_size, self.cell_size)
                
                if node.is_obstacle:
                    pygame.draw.rect(self.screen, self.OBSTACLE_COLOR, rect)
                elif node.visited:
                    pygame.draw.rect(self.screen, self.VISITED_COLOR, rect)
                    
                pygame.draw.rect(self.screen, self.GRID_COLOR, rect, 1)

        # 2. Draw all Nets (Overwrites the red obstacles for locked traces)
        for net in nets:
            # Draw the trace path
            if net.path:
                for node in net.path:
                    rect = pygame.Rect(node.x * self.cell_size, node.y * self.cell_size, self.cell_size, self.cell_size)
                    pygame.draw.rect(self.screen, net.color, rect)
                    pygame.draw.rect(self.screen, self.GRID_COLOR, rect, 1)

            # Draw Start and End Pads using the net's specific color
            start_rect = pygame.Rect(net.start_node.x * self.cell_size, net.start_node.y * self.cell_size, self.cell_size, self.cell_size)
            end_rect = pygame.Rect(net.end_node.x * self.cell_size, net.end_node.y * self.cell_size, self.cell_size, self.cell_size)
            
            pygame.draw.rect(self.screen, net.color, start_rect)
            pygame.draw.rect(self.screen, net.color, end_rect)
            
            # Add a white border so the pads are visually distinct from the trace
            pygame.draw.rect(self.screen, self.PAD_BORDER, start_rect, 2)
            pygame.draw.rect(self.screen, self.PAD_BORDER, end_rect, 2)

        pygame.display.flip()

    def draw_components(self, components):
        """Renders realistic physical chips on the board."""
        CHIP_BODY_COLOR = (40, 40, 45)    # Dark silicon grey
        CHIP_BORDER_COLOR = (100, 100, 110)
        PIN_COLOR = (192, 192, 192)       # Silver metallic
        
        for comp in components:
            # Draw the solid silicon body
            body_rect = pygame.Rect(
                comp.start_x * self.cell_size, 
                comp.start_y * self.cell_size, 
                comp.width * self.cell_size, 
                comp.height * self.cell_size
            )
            pygame.draw.rect(self.screen, CHIP_BODY_COLOR, body_rect)
            pygame.draw.rect(self.screen, CHIP_BORDER_COLOR, body_rect, 2)

            # Draw the metallic pins
            for pin_name, node in comp.pins.items():
                pin_rect = pygame.Rect(
                    node.x * self.cell_size, 
                    node.y * self.cell_size, 
                    self.cell_size, 
                    self.cell_size
                )
                pygame.draw.rect(self.screen, PIN_COLOR, pin_rect)
                pygame.draw.rect(self.screen, (0,0,0), pin_rect, 1) # Dark outline for the pin