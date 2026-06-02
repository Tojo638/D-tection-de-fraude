import networkx as nx
import random
import math

def create_graph( n: int = 100 ) -> nx.Graph :
    """Crée un graphe aléatoire de n noeuds et de probabilité p d'avoir une arête entre deux noeuds."""
    
    if not isinstance( n, int ) :
        raise TypeError("n doit être un int")

    if n < 10 :
        raise ValueError("n doit être >= 10")

    p = round( math.ceil( math.log( n ) ) / ( n - 1 ), 3 )

    G = nx.Graph()
    G.add_nodes_from( range( 1, n + 1 ), color="gray" )

    for node_i in G.nodes() :
        for node_j in G.nodes() :
            if node_i >= node_j :
                continue
            elif random.random() < p :
                G.add_edge( node_i, node_j )
    
    return G