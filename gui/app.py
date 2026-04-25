import pygame
import sys
from core.grid import Grid
from core.net import Net
from core.astar_router import AStarRouter
from gui.renderer import Renderer
from utils.metrics_logger import MetricsLogger # <-- 1. Import the Logger

class App:
    def __init__(self):
        self.grid = Grid(30, 20)
        self._setup_obstacles()
        
        start_node = self.grid.get_node(2, 10)
        end_node = self.grid.get_node(25, 10)
        self.net1 = Net(start_node, end_node)
        
        self.router = AStarRouter(self.grid)
        self.router.initialize_search(self.net1)
        
        self.renderer = Renderer(self.grid, cell_size=25)
        self.running = True
        self.clock = pygame.time.Clock()
        self.steps_per_frame = 3
        
        # 2. Initialize tracking variables
        self.logger = MetricsLogger()
        self.total_compute_time = 0.0
        self.metrics_saved = False

    def _setup_obstacles(self):
        for x in range(10, 15):
            for y in range(5, 15):
                self.grid.add_obstacle(x, y)

    def process_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self):
        if not self.router.is_finished:
            
            # 3. Start timer right before the math begins
            self.logger.start_timer()
            
            for _ in range(self.steps_per_frame):
                result = self.router.step()
                if result is not None:
                    break 
                    
            # 4. Stop timer immediately after and accumulate
            elapsed = self.logger.stop_timer()
            self.total_compute_time += elapsed

        # 5. Save metrics exactly once when finished
        elif not self.metrics_saved:
            self.logger.log_metrics("AStar_8Way", self.grid, self.net1, self.total_compute_time)
            self.metrics_saved = True

    def render(self):
        self.renderer.draw(self.net1)

    def run(self):
        while self.running:
            self.process_events()
            self.update()
            self.render()
            self.clock.tick(60)
            
        pygame.quit()
        sys.exit()