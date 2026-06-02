import networkx as nx

def hasClique( G: nx.Graph, node: str ) -> list[str] :
    """Retourne la liste des noeuds qui forment une clique avec le noeud node dans le graphe G."""
    
    def isClique( G: nx.Graph, nodes: list[str] ) -> bool :
        """Retourne True si les noeuds de la liste nodes forment une clique dans le graphe G, False sinon."""
        
        for i in range( len(nodes) ) :
            for j in range( i + 1, len(nodes) ) :
                if not G.has_edge( nodes[i], nodes[j] ) :
                    return False
        
        return True

    clique = [node]

    for neigh in G.neighbors(node) :
        if isClique( G, clique + [neigh] ) :
            clique.append(neigh)

    if len(clique) < 3 :
        return []
    else :
        return clique

def chercheCliques( G: nx.Graph ) -> list[ list[str] ] :
    """Retourne la liste des cliques du graphe G."""
    
    listeCliques = []

    for node in G.nodes() :
        clique = hasClique( G, node )
        if clique and clique not in listeCliques :
            listeCliques.append(clique)

    return sorted( listeCliques, key=lambda x: len(x), reverse=True )