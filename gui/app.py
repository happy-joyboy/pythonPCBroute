import pygame
import sys
from core.grid import Grid
from core.net import Net
from core.astar_router import AStarRouter
from gui.renderer import Renderer

class App:
    def __init__(self):
        # 1. Initialize the Core State
        self.grid = Grid(30, 20)
        self._setup_obstacles()
        
        # 2. Initialize the Net and Router
        start_node = self.grid.get_node(2, 10)
        end_node = self.grid.get_node(25, 10)
        self.net1 = Net(start_node, end_node)
        self.router = AStarRouter(self.grid)
        
        # 3. Initialize the GUI
        self.renderer = Renderer(self.grid, cell_size=25)
        self.running = True
        self.routed = False

    def _setup_obstacles(self):
        """Helper to keep setup logic clean."""
        for x in range(10, 15):
            for y in range(5, 15):
                self.grid.add_obstacle(x, y)

    def process_events(self):
        """Handle keyboard and mouse inputs."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            # Future: Press 'Space' to start routing, 'R' to reset, etc.

    def update(self):
        """Update backend state (Algorithms run here)."""
        if not self.routed:
            success = self.router.route(self.net1)
            if success:
                print(f"Path found! Length: {len(self.net1.path)} nodes.")
            else:
                print("Routing failed. No valid path exists.")
            self.routed = True

    def render(self):
        """Draw the current state to the screen."""
        self.renderer.draw(self.net1)

    def run(self):
        """The main application loop."""
        while self.running:
            self.process_events()
            self.update()
            self.render()
            
        pygame.quit()
        sys.exit()