import csv
from src.utils import distance_km


def read_walk(filename):
    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        header = next(reader)

        #знаходимо потрібні індекси стовпців
        highway_index = header.index("highway")
        name_index = header.index("name")
        wkt_index = header.index("WKT")
        
        #навіть якщо  стовпця немає програма не ламається: else None
        foot_index = header.index("foot") if "foot" in header else None
        access_index = header.index("access") if "access" in header else None

        graph = {}

        #дозволені для пішоходів дороги
        allowed_highways = {
            "footway",
            "pedestrian",
            "path",
            "steps",
            "residential",
            "living_street",
            "service",
            "unclassified",
            "tertiary",
            "secondary",
            "primary",
            "tertiary_link",
            "secondary_link",
            "primary_link",
            "track"
        }

        for row in reader:
            highway = row[highway_index]
            wkt = row[wkt_index]
            street = row[name_index].strip() or "Без назви"

            #якшо немає стопця використовуємо ""
            foot = row[foot_index].strip().lower() if foot_index is not None else ""
            access = row[access_index].strip().lower() if access_index is not None else ""

            #пропускаємо дороги по яких не можна ходити
            if foot in {"no", "private"}:
                continue
                
            #теж пропускаємо дороги шо не підходять
            if access in {"no", "private"} and foot not in {
                "yes", "designated", "official", "permissive"
            }:
                continue

            if highway in allowed_highways and wkt.startswith("LINESTRING ("):
                coordinates = wkt[len("LINESTRING ("):-1]
                points = coordinates.split(", ")

                vertices = []

                for point in points:
                    numbers = point.split(" ")
                    longitude = float(numbers[0])
                    latitude = float(numbers[1])
                    vertices.append((longitude, latitude))

                for i in range(len(vertices) - 1):
                    a = vertices[i]
                    b = vertices[i + 1]

                    if a not in graph:
                        graph[a] = {}

                    if b not in graph:
                        graph[b] = {}

                    distance = distance_km(a, b)

                    graph[a][b] = {
                        "distance": distance,
                        "street": street
                    }
                    graph[b][a] = {
                        "distance": distance,
                        "street": street
                    }

        return graph

