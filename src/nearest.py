
"""Пошук найближчої вершини графа."""

from src.utils import distance_km

def find_nearest(graph: dict, point: tuple[float, float]) -> tuple[float, float]:
    """Повертає вершину графа (lon, lat), найближчу до точки point."""
    if not graph:
        raise ValueError("Граф порожній")
        
    # беремо першу вершину як стартового кандидата
    nearest = list(graph)[0]
    
    for vertex in graph:
        # якщо знайшли ближчу то запам'ятовуємо її
        if distance_km(point, vertex) < distance_km(point, nearest):
            nearest = vertex

    return nearest
