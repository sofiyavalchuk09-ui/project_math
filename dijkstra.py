"""
Учасник: алгоритм найкоротшого шляху (Дейкстра).

Завдання:
1. Прийняти граф, створений функцією `read_map()` або `read_walk()`.
2. Самостійно реалізувати алгоритм Дейкстри (без готових
   `networkx.shortest_path`, `networkx.dijkstra_path` тощо).
3. Враховувати напрямки ребер: сусіди `graph[v]` — це саме ті
   вершини, у які дозволений перехід з `v`.
4. Використовувати вагу `graph[v][u]["distance"]` у кілометрах.
5. Відновити шлях від початкової вершини до кінцевої.
6. Обробити особливі випадки: однакова стартова і кінцева вершина;
   відсутній шлях; початкової чи кінцевої вершини немає у графі.
7. Протестувати алгоритм на маленькому тестовому графі,
   автомобільному й пішохідному графах Львова.

Контракт для команди:
    dijkstra(graph, start, end) -> (path, distance)

Формат графа:
    {
        (lon1, lat1): {
            (lon2, lat2): {"distance": 0.15, "street": "Назва"}
        }
    }

Результат:
    path — список ВЕРШИН [(lon, lat), ...] у порядку маршруту;
    distance — сумарна довжина маршруту в КІЛОМЕТРАХ.
    Якщо шляху немає, повернути ([], float("inf")).

Приклад перевірки після реалізації:
    >>> a, b, c = (0, 0), (1, 0), (2, 0)
    >>> graph = {
    ...     a: {b: {"distance": 1.0, "street": "А"},
    ...         c: {"distance": 9.0, "street": "В"}},
    ...     b: {c: {"distance": 2.0, "street": "Б"}},
    ...     c: {}
    ... }
    >>> dijkstra(graph, a, c)
    ([(0, 0), (1, 0), (2, 0)], 3.0)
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

        for neighbor, edge in graph.get(vertex, {}).items():
            new_distance = current_distance + edge["distance"]
            if new_distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_distance
                previous[neighbor] = vertex
                heapq.heappush(queue, (new_distance, neighbor))

    return [], float("inf")
