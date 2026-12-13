
import argparse
import osmnx as ox


def convert_map(input_path, output_path): 
    if "foot" not in ox.settings.useful_tags_way:          #перевіряємо чи є тег foot
        ox.settings.useful_tags_way.append("foot")         #якшо немає додаємо(це для read_walk.py)

    graph = ox.graph_from_xml(                             #тут чи зчитуємо карту
        input_path, simplify=False, retain_all=True        #зберігаємо проміжні вершини і компоненти
    )

    edges = ox.convert.graph_to_gdfs(graph, nodes=False)   #перетворюємо граф на таблицю ребер
    edges = edges[edges["highway"].notna()].copy()         #забираємо записи без типу дороги

    edges["WKT"] = edges.geometry.to_wkt()
    edges["name"] = edges.get("name", "")
    edges["oneway"] = edges["oneway"].replace({
        True: "yes", False: "no"
    })
    edges["foot"] = edges.get("foot", "")
    edges["access"] = edges.get("access", "")

    edges[[
        "highway", "name", "oneway",
        "foot", "access", "WKT"
    ]].to_csv(output_path, index=False)                    #записуємо в csv такі стовпці

    print(f"Карту збережено: {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(                      #дозволяє запускати файл через термінал
        description="Конвертація карти OSM у CSV"
    )
    parser.add_argument(
        "--input", default="data/map.osm",                 #можемо передати файл, або використати готовий
        help="Шлях до вхідного OSM-файлу"
    )
    parser.add_argument(
        "--output", default="data/map.csv",                #так само як з інпутом
        help="Шлях до вихідного CSV-файлу"
    )

    args = parser.parse_args()                             #читає аргументи командного рядка
    convert_map(args.input, args.output)                   #запускає конвертацію
    
