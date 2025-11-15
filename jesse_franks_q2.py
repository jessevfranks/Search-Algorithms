import heapq
import math

import pandas as pd

"""
2.1
Search Method | Travel Time | Nodes Expanded (does not count goal node)
DFS | 13, 21, 10 | 4, 7, 3
BFS | 12, 12, 10 | 7, 7, 6
IDS | 9, 12, 10  | 13, 19, 13 (recounting nodes expanded from previous iterations)
GBFS| 9, 9, 10   | 2, 3, 3 
A*  | 9, 9, 7    | 2, 3, 3
UCS | 9, 9, 7    | 2, 3, 3

A* and UCS produced the best results, which makes sense since they both guarantee finding the optimal path.
In practice, A* will likely run faster since it uses a heuristic function that should reduce the number of 
nodes expanded.

Informed search algorithms performed better overall than all of the uninformed ones. This is because they
utilize edge weights and/or heuristics to inform them of which routes are best, while uninformed ones simply
return the first one they find, which in most cases will not be optimal.

A better heuristic for campus navigation may be manhattan distance. Assuming that the campus is organized
roughly into "city block", this distance will more accurately represent how far away a goal is.

"""

# 2.2
class FindRoutes:
    buildings = pd.read_csv('buildings.csv')
    walkways = pd.read_csv('walkways.csv')
    graph = {
        1: {2: 3, 4: 4, 5: 5},
        2: {1: 3, 3: 3, 5: 2},
        3: {2: 3, 6: 3},
        4: {1: 4, 5: 2, 7: 5},
        5: {1: 5, 2: 2, 4: 2, 6: 2, 8: 4},
        6: {3: 3, 5: 2, 8: 4},
        7: {4: 5, 8: 6},
        8: {5: 4, 6: 4, 7: 6},
    }

    def uniform_cost_search(self, start_id: int, end_id: int):
        distances = {node: float('inf') for node in self.graph}
        visited = set()
        distances[start_id] = float(0)
        predecessors = {node: -1 for node in self.graph}

        priority_queue = [(0, start_id)]

        while priority_queue:
            distance, current_building = heapq.heappop(priority_queue)

            if current_building == end_id:
                break

            if current_building in visited:
                continue

            visited.add(current_building)

            for neighbor, weight in self.graph[current_building].items():
                if distance + weight < distances[neighbor]:
                    distances[neighbor] = distance + weight
                    predecessors[neighbor] = current_building
                    heapq.heappush(priority_queue, (distance + weight, neighbor))


        path = []
        current = end_id
        while current != -1:
            path.insert(0, current)
            current = predecessors[current]

        self.read_path(path, distances[end_id])

    def read_path(self, path, total_time):
        start_name = self.buildings.loc[self.buildings['building_id'] == path[0], 'building_name'].item()
        print(f"Start at {start_name}")

        for i in range(len(path) - 1):
            from_id = path[i]
            to_id = path[i + 1]

            to_name = self.buildings.loc[self.buildings['building_id'] == to_id, 'building_name'].item()

            path_time = self.walkways.loc[
                (self.walkways['building1_id'] == from_id) &
                (self.walkways['building2_id'] == to_id) |
                (self.walkways['building2_id'] == from_id) &
                (self.walkways['building1_id'] == to_id)
                ,
                'travel_time'
            ].item()

            if i == len(path) - 2:
                print(f"Arrive at {to_name}")
            else:
                print(f"Walk to {to_name} - {path_time} min")

        print(f"Total time: {total_time} minutes")