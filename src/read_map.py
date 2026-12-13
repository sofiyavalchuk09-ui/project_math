import csv
from src.utils import distance_km


def read_map(filename):
    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        header = next(reader)

        #знаходимо індекси стовпців
        highway_index = header.index("highway")
        name_index = header.index("name")
        wkt_index = header.index("WKT")
        oneway_index = header.index("oneway")


        graph = {}

        #тут лише дороги по яких можна їздити автомобілем
        allowed_highways = {
            "motorway", "trunk", "primary", "secondary",
            "tertiary", "residential", "living_street",
            "unclassified", "service",
            "motorway_link", "trunk_link", "primary_link",
            "secondary_link", "tertiary_link"
        }


        for row in reader:
            highway = row[highway_index]                            #тип дороги
            wkt = row[wkt_index]                                    #кординати ділянки дороги
            street = row[name_index].strip() or "Без назви"         #назва вулиці
            oneway = row[oneway_index].strip().lower()              #чи є односторонній рух

            if highway in allowed_highways and wkt.startswith("LINESTRING ("):   #перевіряємо тип дороги і геометрію
                coordinates = wkt[len("LINESTRING ("):-1]                        #LINESTRING (24.01 49.82, 24.02 49.83, 24.03 49.84)
                points = coordinates.split(", ")                                   

                vertices = []
                
                #створюємо вершини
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




