import networkx as nx
from generete_graph import create_graph
from visualisation import visualisation

if __name__ == "__main__" :
    N = int( input("Entrez le nombre de noeuds du graphe (>= 10) : ") )

    G = create_graph( N )
    print( f"Graphe créé avec {G.number_of_nodes()} noeuds et {G.number_of_edges()} arêtes." )

    visualisation(G)