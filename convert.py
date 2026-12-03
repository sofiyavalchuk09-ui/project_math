import osmnx as ox

ox.settings.useful_tags_way += ["foot"]

graph = ox.graph_from_xml("map.osm", simplify=False, retain_all=True)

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
    "highway",
    "name",
    "oneway",
    "foot",
    "access",
    "WKT"
]].to_csv("map1.csv", index=False)



