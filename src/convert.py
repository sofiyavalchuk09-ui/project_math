
import argparse
import osmnx as ox


def convert_map(input_path, output_path):
    if "foot" not in ox.settings.useful_tags_way:
        ox.settings.useful_tags_way.append("foot")

    graph = ox.graph_from_xml(
        input_path, simplify=False, retain_all=True
    )

    edges = ox.convert.graph_to_gdfs(graph, nodes=False)
    edges = edges[edges["highway"].notna()].copy()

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
    ]].to_csv(output_path, index=False)

    print(f"Карту збережено: {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Конвертація карти OSM у CSV"
    )
    parser.add_argument(
        "--input", default="data/map.osm",
        help="Шлях до вхідного OSM-файлу"
    )
    parser.add_argument(
        "--output", default="data/map.csv",
        help="Шлях до вихідного CSV-файлу"
    )

    args = parser.parse_args()
    convert_map(args.input, args.output)
