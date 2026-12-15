import copy
from collections import defaultdict, deque

from global_utils.logger import logger
from global_utils.utils import read_file


def parse_data(contents: list[str]) -> dict[str, set[str]]:
    graph: dict[str, set[str]] = defaultdict(set)
    for line in contents:
        node, connections = line.split("-")
        for neighbor in connections.split(","):
            graph[node].add(neighbor)
            graph[neighbor].add(node)
    return graph


def eccentricity(graph: dict[str, set[str]], start: str) -> int:
    distances = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)
    return max(distances.values())


def find_center(graph: dict[str, set[str]]) -> str:
    return min(graph, key=lambda node: eccentricity(graph, node))


def find_center_second(graph: dict[str, set[str]]):
    graph_c = copy.deepcopy(graph)
    review = set(graph)
    while len(review) > 1:
        nodes = [node for node in graph_c if len(graph_c[node]) < 4]
        if not nodes:
            return None  # Bucle infinito hay mas de un nodo en el grafo y no puedo borrar nada
        for node in nodes:
            connections = graph_c[node]
            review.remove(node)
            del graph_c[node]
            for conn in connections:
                graph_c[conn].remove(node)
    return review.pop()


def do_part_1() -> int:
    logger.info("Part 1")
    lines = read_file("data/input.txt")
    graph = parse_data(lines)
    ID = find_center(graph)
    # el nodo central de un grafo es el que tiene la excentricidad mas baja
    # excentricidad es la distancia al nodo mas lejano desde el mediante bfs
    logger.info(f"Center Node ID: {ID}")
    # Eliminando los nodos con menor cantidad de conexiones
    ID = find_center_second(graph)
    logger.info(f"Center Node ID using Second: {ID}")
    return ID
