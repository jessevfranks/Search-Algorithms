import heapq
import math


def find_shortest_path(start, goal, grid):
    if grid[start[0]][start[1]] or grid[goal[0]][goal[1]]:
        return None

    visited = set()
    predecessors = {start: None}
    distances = [[float('inf') for y in range(len(grid[0]))] for x in range(len(grid))]
    distances[start[0]][start[1]] = 0
    priority_queue = [(euclidean_distance(start, goal), start)]
    move_set = [(1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)]

    while priority_queue:
        distance, node = heapq.heappop(priority_queue)

        if node == goal:
            break

        if node in visited:
            continue

        visited.add(node)

        for move in move_set:
            moved_node = (node[0] + move[0], node[1] + move[1])

            if not valid_position(moved_node, grid):
                continue

            step_cost = 1 if move[0] == 0 or move[1] == 0 else math.sqrt(2)
            true_cost = step_cost + distances[node[0]][node[1]]
            total_cost = true_cost + euclidean_distance(moved_node, goal)

            if true_cost < distances[moved_node[0]][moved_node[1]]:
                distances[moved_node[0]][moved_node[1]] = true_cost
                predecessors[moved_node] = node
                heapq.heappush(priority_queue, (total_cost, moved_node))

    if distances[goal[0]][goal[1]] == float('inf'): return None

    path = []
    current = goal
    while current in predecessors:
        path.insert(0, current)
        current = predecessors[current]

    return path


def euclidean_distance(current, goal):
    xs = current[0] - goal[0]
    ys = current[1] - goal[1]
    return math.sqrt(xs ** 2 + ys ** 2)


def valid_position(position, grid):
    if position[0] < 0 or position[0] >= len(grid):
        return False
    elif position[1] < 0 or position[1] >= len(grid[0]):
        return False
    elif grid[position[0]][position[1]] is True:
        return False

    return True
