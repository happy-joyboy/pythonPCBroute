
#The Wire Definition

class Net:
    def __init__(self, start_node, end_node):
        self.start_node = start_node
        self.end_node = end_node
        self.path = []  # Will store the final list of Nodes