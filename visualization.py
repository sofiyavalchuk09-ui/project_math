"""Візуалізація найкоротшого маршруту за допомогою OSMnx та matplotlib."""

import networkx as nx
import osmnx as ox
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter


def dict_to_nx(graph_dict: dict) -> nx.MultiDiGraph:
    """Перетворює словник графа у формат NetworkX MultiDiGraph.

    >>> p1, p2 = (24.0, 49.8), (24.1, 49.9)
    >>> G = dict_to_nx({p1: {p2: {"distance": 1.5, "street": "Тестова"}}})
    >>> len(G.nodes), len(G.edges)
    (2, 1)
    """
    G = nx.MultiDiGraph()
    G.graph["crs"] = "epsg:4326"

    for u, neighbors in graph_dict.items():
        G.add_node(u, x=u[0], y=u[1])
        for v, data in neighbors.items():
            G.add_node(v, x=v[0], y=v[1])
            G.add_edge(
                u,
                v,
                length=data["distance"] * 1000,
                name=data.get("street", "")
            )

    return G


def visualize_route(
    graph_dict: dict,
    path: list,
    distance: float,
    save_path: str = "route.gif"
):
    """Показує анімацію маршруту у вікні та зберігає її у GIF.

    >>> visualize_route({}, [], 0.0)
    Маршрут не знайдено (порожній список) — візуалізацію скасовано.
    """
    if not path:
        print("Маршрут не знайдено (порожній список) — візуалізацію скасовано.")
        return

    G = dict_to_nx(graph_dict)
    bg_color = "#BACEF9"

    fig, ax = ox.plot_graph(
        G,
        node_size=0,
        edge_color="#E13895",
        edge_linewidth=0.6,
        bgcolor=bg_color,
        figsize=(10, 8),
        show=False,
        close=False
    )
    fig.set_frameon(True)
    fig.set_facecolor(bg_color)
    ax.set_title(
        f"Найкоротший маршрут (довжина: {distance:.2f} км)",
        color="black",
        fontsize=13,
        pad=12
    )

    ax.plot(*path[0], "o", color="#7312E1", markersize=11, zorder=4, label="Старт")
    ax.plot(*path[-1], "o", color="#D0A8F6", markersize=11, zorder=4, label="Фініш")
    ax.legend(loc="upper right", facecolor=bg_color, edgecolor="#891C80", labelcolor="black")

    line, = ax.plot([], [], color="#0D0BA1", linewidth=3.5, zorder=3)
    dot, = ax.plot([], [], "o", color="white", markersize=5, zorder=5)

    max_anim_frames = min(len(path), 70)
    step = max(1, len(path) // max_anim_frames)
    frame_indices = list(range(0, len(path), step))
    if frame_indices[-1] != len(path) - 1:
        frame_indices.append(len(path) - 1)

    def update(frame):
        if frame < len(frame_indices):
            i = frame_indices[frame]
        else:
            i = len(path) - 1
        xs, ys = zip(*path[:i + 1])
        line.set_data(xs, ys)
        dot.set_data([xs[-1]], [ys[-1]])
        return line, dot

    animation = FuncAnimation(
        fig,
        update,
        frames=len(frame_indices) + 15,
        interval=50,
        blit=False,
        repeat=False
    )
    animation.save(
        save_path,
        writer=PillowWriter(fps=15),
        dpi=100,
        savefig_kwargs={"facecolor": bg_color}
    )
    print(f"Анімацію збережено у файл: {save_path}")

    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    import doctest
    import importlib.util
    from dijkstra import dijkstra
    from nearest import find_nearest

    doctest.testmod()

    spec = importlib.util.spec_from_file_location("read_map_mod", "read_map-2.py")
    read_map_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(read_map_mod)

    graph = read_map_mod.read_map("map.csv")
    print(f"Завантажено вершин: {len(graph)}")

    start_node = find_nearest(graph, (24.0170, 49.8120))
    end_node = find_nearest(graph, (24.0500, 49.8180))

    path, dist = dijkstra(graph, start_node, end_node)
    print(f"Довжина маршруту: {dist:.3f} км | Кількість вершин у шляху: {len(path)}")

    visualize_route(graph, path, dist)
