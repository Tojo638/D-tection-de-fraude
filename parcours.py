import networkx as nx
from collections import deque

def DFS( G: nx.Graph, node_0: str ) -> int :
    """Parcours en profondeur du graphe G à partir du noeud node_0. Retourne le nombre de noeuds visités."""
    
    if not node_0 in G :
        raise ValueError( f"{node_0} n'est pas dans G" )
    
    stack = [node_0]
    visited = set([node_0])
    G.nodes[node_0]["color"] = "green"

    while stack :
        node_i = stack.pop()

        for neigh in G.neighbors(node_i) :
            if neigh not in visited :
                visited.add(neigh)
                G.nodes[neigh]["color"] = "green"
                stack.append(neigh)
    
    return len(visited)

def BFS( G: nx.Graph, node_0: str ) -> int :
    """Parcours en largeur du graphe G à partir du noeud node_0. Retourne le nombre de noeuds visités."""
    
    if not node_0 in G :
        raise ValueError( f"{node_0} n'est pas dans G" )
    
    queue = deque([node_0])
    G.nodes[node_0]["color"] = "blue"
    i = 1

    while queue :
        node_i = queue.popleft()

        for neigh in G.neighbors(node_i) :
            if G.nodes[neigh]["color"] == "gray" :
                G.nodes[neigh]["color"] = "blue"
                queue.append(neigh)
                i += 1

    return i

def calculDistance( G: nx.Graph, node_0: str ) -> dict :
    """Calcule la distance minimale de chaque noeud à node_0 dans le graphe G. Retourne un dictionnaire avec les distances."""
    
    if not node_0 in G :
        raise ValueError( f"{node_0} n'est pas dans G" )
    
    queue = deque([node_0])
    distances = {}

    for node in G.nodes() :
        distances[node] = float("inf")

    distances[node_0] = 0

    while queue :
        node_i = queue.popleft()
        G.nodes[node_i]["color"] = "yellow"

        for neigh in G.neighbors(node_i) :
            if distances[neigh] == float("inf") :
                distances[neigh] = distances[node_i] + 1
                queue.append(neigh)

    return distances