from core.grid import Grid
from core.net import Net
from core.component import Component
from core.multi_net_manager import MultiNetManager

class MapLoader:
    
    @staticmethod
    def load_deadlock_test():
        """Your exact Level 3 deadlock test, abstracted."""
        grid = Grid(30, 20)
        manager = MultiNetManager()
        
        # Abstracted Obstacle
        for x in range(10, 15):
            for y in range(5, 15):
                grid.add_obstacle(x, y)

        net1 = Net(grid.get_node(15, 0), grid.get_node(15, 19), color=(50, 200, 50))
        net2 = Net(grid.get_node(2, 10), grid.get_node(27, 10), color=(255, 200, 50))
        
        manager.add_net(net1)
        manager.add_net(net2)
        return grid, manager, [] # Empty component list for this basic map

    @staticmethod
    def load_microcontroller_board():
        """A realistic EDA view using physical components."""
        grid = Grid(40, 30)
        manager = MultiNetManager()
        components = []

        # 1. Place a main IC (Microcontroller) in the center
        mcu = Component(grid, "MCU", start_x=15, start_y=10, width=10, height=8)
        # Add pins to the edges of the MCU
        mcu.add_pin("PIN_1", local_x=0, local_y=2)
        mcu.add_pin("PIN_2", local_x=0, local_y=5)
        mcu.add_pin("PIN_8", local_x=9, local_y=2)
        components.append(mcu)

        # 2. Place a Sensor on the left
        sensor = Component(grid, "SENSOR", start_x=2, start_y=5, width=4, height=4)
        sensor.add_pin("OUT", local_x=3, local_y=2)
        components.append(sensor)

        # 3. Place an Output Header on the right
        header = Component(grid, "HEADER", start_x=34, start_y=20, width=3, height=6)
        header.add_pin("IN_1", local_x=0, local_y=1)
        header.add_pin("IN_2", local_x=0, local_y=4)
        components.append(header)

        # 4. Connect the Nets using the Component Pins
        manager.add_net(Net(sensor.get_pin("OUT"), mcu.get_pin("PIN_1"), color=(50, 255, 255)))
        manager.add_net(Net(mcu.get_pin("PIN_8"), header.get_pin("IN_1"), color=(255, 100, 255)))
        manager.add_net(Net(mcu.get_pin("PIN_2"), header.get_pin("IN_2"), color=(255, 200, 50)))

        return grid, manager, components