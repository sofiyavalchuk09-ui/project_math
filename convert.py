import osmnx as ox

graph = ox.graph_from_xml("map.osm", simplify=False, retain_all=True)

edges = ox.convert.graph_to_gdfs(graph, nodes=False)

edges = edges[edges["highway"].notna()].copy()

edges["WKT"] = edges.geometry.to_wkt()
edges["name"] = edges.get("name", "")

edges["oneway"] = edges["oneway"].replace({
    True: "yes",
    False: "no"
})

edges[["highway", "name", "oneway", "WKT"]].to_csv("map.csv", index=False)


