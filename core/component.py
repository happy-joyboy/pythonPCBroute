class Component:
    def __init__(self, grid, name, start_x, start_y, width, height):
        self.name = name
        self.grid = grid
        self.start_x = start_x
        self.start_y = start_y
        self.width = width
        self.height = height
        self.pins = {}

        self._place_body_on_grid()

    def _place_body_on_grid(self):
        """Turns the physical area of the chip into obstacles on the grid."""
        for x in range(self.start_x, self.start_x + self.width):
            for y in range(self.start_y, self.start_y + self.height):
                self.grid.add_obstacle(x, y)

    def add_pin(self, pin_name, local_x, local_y):
        """
        Adds a connecting pad relative to the component's origin.
        Crucially, it un-marks the pin location as an obstacle so nets can connect to it.
        """
        global_x = self.start_x + local_x
        global_y = self.start_y + local_y
        
        node = self.grid.get_node(global_x, global_y)
        if node:
            node.is_obstacle = False # The pad itself must be routable
            self.pins[pin_name] = node

    def get_pin(self, pin_name):
        return self.pins.get(pin_name)