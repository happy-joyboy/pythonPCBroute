import heapq
from core.heuristics import octile_distance

class AStarRouter:
    def __init__(self, grid):
        self.grid = grid

    def route(self, net):
        # Priority queue stores tuples: (f_score, counter, node)
        open_set = []
        counter = 0  # Tie-breaker to prevent heapq from comparing Node objects directly
        
        start_node = net.start_node
        end_node = net.end_node
        
        # g_score dictionary tracks the absolute cheapest known cost from start to a node
        g_score = {start_node: 0}
        
        # Initial f_score is purely heuristic since g(start) is 0
        f_score_start = octile_distance(start_node, end_node)
        heapq.heappush(open_set, (f_score_start, counter, start_node))
        
        start_node.visited = True
        
        # closed_set tracks nodes that have been fully evaluated
        closed_set = set()

        while open_set:
            # Pop the node with the lowest f_score
            _, _, current = heapq.heappop(open_set)

            # Target reached! Backtrack to build the final trace
            if current == end_node:
                return self._reconstruct_path(current, net)
                
            closed_set.add(current)

            for neighbor in self.grid.get_neighbors(current):
                if neighbor in closed_set:
                    continue
                    
                # Mark as visited for our Pygame visualization
                neighbor.visited = True 
                
                # Determine precise movement cost
                is_diagonal = (current.x != neighbor.x) and (current.y != neighbor.y)
                step_cost = 1.414 if is_diagonal else 1.0
                
                tentative_g_score = g_score[current] + step_cost
                
                # If we found a strictly cheaper path to this neighbor, update it
                if tentative_g_score < g_score.get(neighbor, float('inf')):
                    neighbor.parent = current
                    g_score[neighbor] = tentative_g_score
                    
                    # f(n) = g(n) + h(n)
                    f_score = tentative_g_score + octile_distance(neighbor, end_node)
                    
                    # Push to the queue for future evaluation
                    counter += 1
                    heapq.heappush(open_set, (f_score, counter, neighbor))

        return False # No valid path exists

    def _reconstruct_path(self, current_node, net):
        path = []
        while current_node is not None:
            path.append(current_node)
            current_node = current_node.parent
        path.reverse()
        net.path = path
        return True