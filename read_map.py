import csv
import math


def distance_km(a, b):
    lon1, lat1 = a
    lon2, lat2 = b

    lat1 = math.radians(lat1)
    lat2 = math.radians(lat2)

    d_lat = lat2 - lat1
    d_lon = math.radians(lon2 - lon1)

    h = (math.sin(d_lat / 2) ** 2
         + math.cos(lat1) * math.cos(lat2)
         * math.sin(d_lon / 2) ** 2)

    c = 2 * math.asin(math.sqrt(min(1, max(0, h))))

    return 6371 * c


def read_map(filename):
    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        header = next(reader)

        highway_index = header.index("highway")
        name_index = header.index("name")
        wkt_index = header.index("WKT")
        oneway_index = header.index("oneway")


        graph = {}


        allowed_highways = {
            "motorway", "trunk", "primary", "secondary",
            "tertiary", "residential", "living_street",
            "unclassified", "service",
            "motorway_link", "trunk_link", "primary_link",
            "secondary_link", "tertiary_link"
        }


        for row in reader:
            highway = row[highway_index]
            wkt = row[wkt_index]
            street = row[name_index].strip() or "Без назви"
            oneway = row[oneway_index].strip().lower()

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

                    if oneway == "yes":
                        graph[a][b] = {"distance": distance, "street": street}

                    elif oneway == "-1":
                        graph[b][a] = {"distance": distance, "street": street}

                    else:
                        graph[a][b] = {"distance": distance, "street": street}
                        graph[b][a] = {"distance": distance, "street": street}


        return graph



if __name__ == "__main__":
    graph = read_map("map.csv")
