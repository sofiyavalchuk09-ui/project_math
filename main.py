"""
Учасник: CLI та з'єднання частин проєкту.

Завдання:
1. Реалізувати інтерфейс командного рядка через `argparse`
   (обов'язкова вимога курсового проєкту).
2. Приймати від користувача рядки `--source` і `--destination`:
   координати формату "longitude,latitude" (наприклад, "24.01,49.82").
3. Додати `--mode car|walk` для вибору способу пересування.
4. Залежно від режиму завантажувати граф:
      car  -> read_map("map.csv")
      walk -> read_walk("map1.csv")
   За потреби передбачити необов'язковий аргумент шляху до CSV.
5. Перетворити координатні рядки у кортежі з двох `float`;
   повідомляти про некоректний формат вводу.
6. Через `find_nearest()` вибрати найближчі вершини графа.
7. Через `dijkstra()` знайти маршрут і сумарну відстань.
8. Вивести маршрут як список пар послідовних вершин:
      [(source_1, dest_1), (source_2, dest_2), ...]
   і загальну довжину у кілометрах.
9. Якщо маршруту немає — вивести зрозуміле повідомлення.
10. Домовитися зі Златою, як передати знайдений шлях
    у її `visualization.py` (якщо візуалізація вже готова).
11. Протестувати автомобільний та пішохідний режими.

Контракти інших учасників:
    read_map(filename) -> graph
    read_walk(filename) -> graph
    find_nearest(graph, point) -> vertex
    dijkstra(graph, start, end) -> (path, distance)
    # path від Дейкстри — список ВЕРШИН, а не список пар.

Приклад запуску після реалізації:
    python main.py --source "24.019,49.808" \
        --destination "24.033,49.826" --mode walk

Зауваження:
    Вивід пар ребер створюється тут із `path`:
        list(zip(path, path[1:]))
    Не використовуйте готовий алгоритм найкоротшого шляху з бібліотек.
"""

import argparse
import os

from read_map import read_map
from read_walk import read_walk
from nearest import find_nearest
from dijkstra import dijkstra


def parse_point(text):
    """Перетворює рядок "longitude,latitude" у кортеж (float, float)."""
    parts = text.split(",")
    if len(parts) != 2:
        return None
    try:
        longitude = float(parts[0])
        latitude = float(parts[1])
    except ValueError:
        return None
    return (longitude, latitude)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True)
    parser.add_argument("--destination", required=True)
    parser.add_argument("--mode", choices=["car", "walk"], default="car")
    parser.add_argument("--csv")
    parser.add_argument("--visualize", action="store_true")
    args = parser.parse_args()

    # Перетворюємо рядки "lon,lat" у кортежі з двох чисел
    source = parse_point(args.source)
    destination = parse_point(args.destination)
    if source is None or destination is None:
        print(
            'Координати вводьте у форматі "longitude,latitude", наприклад "24.01,49.82"'
        )
        return

    # Вибираємо файл з картою
    if args.csv:
        filename = args.csv
    elif args.mode == "car":
        filename = "map.csv"
    else:
        filename = "map1.csv"
        if not os.path.exists(filename):
            print("map1.csv не знайдено, використовую map.csv")
            filename = "map.csv"
    if not os.path.exists(filename):
        print("Файл карти не знайдено:", filename)
        return

    # Завантажуємо граф залежно від режиму
    if args.mode == "car":
        graph = read_map(filename)
    else:
        graph = read_walk(filename)
    if not graph:
        print("Граф порожній: перевірте файл з картою")
        return

    # Знаходимо найближчі вершини і шлях між ними
    start = find_nearest(graph, source)
    end = find_nearest(graph, destination)
    path, distance = dijkstra(graph, start, end)
    if not path:
        print("Маршрут не знайдено")
        return

    # Перетворюємо список вершин у список пар: [(a, b), (b, c), ...]
    pairs = list(zip(path, path[1:]))
    print("Маршрут:")
    for pair in pairs:
        print(pair)
    print("Загальна довжина:", round(distance, 3), "км")
    if args.visualize:
        from visual_forgit import visualize_route

        visualize_route(graph, path, distance)


if __name__ == "__main__":
    main()
