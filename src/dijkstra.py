"""
Алгоритм найкоротшого шляху (Дейкстра).
"""

import heapq


def dijkstra(graph: dict, start: tuple, end: tuple) -> tuple[list, float]:
    """Знайти найкоротший шлях і його довжину (км) алгоритмом Дейкстри."""
    if start not in graph or end not in graph:
        return [], float("inf")

    distances = {start: 0.0}
    previous = {}
    queue = [(0.0, start)]

    while queue:
        current_distance, vertex = heapq.heappop(queue)

        # застарілий запис у черзі
        if current_distance > distances[vertex]:
            continue

        if vertex == end:
            path = [end]
            while path[-1] != start:
                path.append(previous[path[-1]])
            path.reverse()
            return path, current_distance

        # перевірка всіх сусідів поточної вершини
        for neighbor, edge in graph.get(vertex, {}).items():
            new_distance = current_distance + edge["distance"]
            # при знаходжені коротшого шляху, запам'ятовуємо його
            if new_distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_distance
                previous[neighbor] = vertex
                heapq.heappush(queue, (new_distance, neighbor))

    return [], float("inf")
