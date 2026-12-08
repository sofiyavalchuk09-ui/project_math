"""
Учасник: пошук найближчої вершини графа.

Завдання:
1. Прийняти готовий автомобільний або пішохідний граф.
2. Прийняти координати користувача як кортеж (longitude, latitude).
3. Самостійно знайти вершину графа, найближчу до цих координат.
4. Для географічної відстані використати формулу гаверсинусів;
   можна імпортувати готову `distance_km()` із `read_map.py`.
5. Повернути саме координати вершини, що вже існує у словнику.
6. Коректно обробити порожній граф (наприклад, підняти ValueError).
7. Перевірити роботу на кількох точках Львова та простому графі.

Контракт для команди:
    find_nearest(graph, point) -> (lon, lat)

Аргументи:
    graph — словник графа від `read_map` / `read_walk`;
    point — координати користувача `(longitude, latitude)`.

Результат:
    Найближча ВЕРШИНА графа як кортеж `(longitude, latitude)`.
    Функція НЕ повинна змінювати граф.

Приклад перевірки після реалізації:
    >>> graph = {(24.0, 49.8): {}, (24.1, 49.9): {}}
    >>> find_nearest(graph, (24.001, 49.801))
    (24.0, 49.8)
"""


"""Пошук найближчої вершини графа."""

import math

def distance_km(point1, point2):
    """Відстань між двома точками (lon, lat) у кілометрах (формула гаверсинусів)."""
    lon1, lat1 = map(math.radians, point1)
    lon2, lat2 = map(math.radians, point2)

    a = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(a))


def find_nearest(graph: dict, point: tuple[float, float]) -> tuple[float, float]:
    """Повертає вершину графа (lon, lat), найближчу до точки point."""
    if not graph:
        raise ValueError("Граф порожній")

    nearest = list(graph)[0]
    for vertex in graph:
        if distance_km(point, vertex) < distance_km(point, nearest):
            nearest = vertex

    return nearest
