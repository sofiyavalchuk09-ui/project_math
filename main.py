"""
З'єднання частин проєкту.
"""

import argparse
import os
from src.read_map import read_map
from src.read_walk import read_walk
from src.nearest import find_nearest
from src.dijkstra import dijkstra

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

    parser = argparse.ArgumentParser(
        description="Пошук найкоротшого маршруту на карті OpenStreetMap"
    )
    parser.add_argument(
        "--source", required=True,
        help="Початкові координати у форматі longitude,latitude"
    )
    parser.add_argument(
        "--destination", required=True,
        help="Кінцеві координати у форматі longitude,latitude"
    )
    parser.add_argument(
        "--mode", choices=["car", "walk"], default="car",
        help="Спосіб пересування: car (авто) або walk (пішки)"
    )
    parser.add_argument(
        "--path",
        help="Шлях до файлу карти у форматі CSV або OSM"
    )
    parser.add_argument(
        "--visualize", action="store_true",
        help="Створити візуалізацію маршруту"
    )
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
    if args.path:
        filename = args.path
    elif args.mode == "car":
        filename = "data/map.csv"
    else:
        filename = "data/map1.csv"

    if not os.path.exists(filename):
        print("Файл карти не знайдено:", filename)
        return


    # Перевіряємо формат карти
    extension = os.path.splitext(filename)[1].lower()

    if extension == ".osm":
        from src.convert import convert_map

        csv_file = os.path.splitext(filename)[0] + "_converted.csv"
        convert_map(filename, csv_file)
        filename = csv_file

    elif extension != ".csv":
        print("Підтримуються лише файли .osm та .csv")
        return



    # Завантажуємо граф залежно від режиму
    try:
        if args.mode == "car":
            graph = read_map(filename)
        else:
            graph = read_walk(filename)
    
    except (ValueError, IndexError, StopIteration, KeyError) as error:
        print("Помилка: неправильний формат вхідного файлу")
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
    print(pairs)
    print("Загальна довжина:", round(distance, 3), "км")
    if args.visualize:
        from src.visualization import visualize_route

        visualize_route(graph, path, distance)


if __name__ == "__main__":
    main()

