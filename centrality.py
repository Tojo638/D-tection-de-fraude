import networkx as nx
from parcours import calculDistance

def degreeMoyen( G: nx.Graph ) -> float :
    """Retourne le degré moyen du graphe G."""
    
    return 2 * G.number_of_edges() / G.number_of_nodes()

def centreParDegree( G: nx.Graph ) -> dict :
    """Retourne le noeud le plus central du graphe G selon la centralité par degré."""
    
    node_0 = next( iter( G.nodes() ) )
    centre = { node_0: G.degree(node_0) }

    for node in G.nodes() :
        firstValue = next( iter( centre.values() ) )
        if G.degree(node) > firstValue :
            centre = { node: G.degree(node) }
        elif G.degree(node) == firstValue :
            centre[node] = G.degree(node)

    return centre

def centreParProximite( G: nx.Graph ) -> dict :
    """Retourne le noeud le plus central du graphe G selon la centralité par proximité avec sa distance moyenne à tous les autres noeuds."""
    
    node_0 = next( iter( G.nodes() ) )
    centre = { node_0: sum( calculDistance( G, node_0 ).values() ) }

    for node in G.nodes() :
        firstValue = next( iter( centre.values() ) )
        if sum( calculDistance( G, node ).values() ) < firstValue :
            centre = { node: sum( calculDistance( G, node ).values() ) }
        elif sum( calculDistance( G, node ).values() ) == firstValue :
            centre[node] = sum( calculDistance( G, node ).values() )

    for node in centre :
        centre[node] = centre[node] / ( G.number_of_nodes() - 1 )

    return centre

def centreParIntermediarite( G: nx.Graph ) -> dict :
    """Retourne le noeud le plus central du graphe G selon la centralité par intermédiarité avec sa distance moyenne à tous les autres noeuds."""
    pass

def chercheDiametre( G: nx.Graph ) -> dict :
    """Retourne le diamètre du graphe G avec les noeuds qui ont ce diamètre."""
    
    node_0 = next( iter( G.nodes() ) )
    maxDistance = max( calculDistance( G, node_0 ).values() )
    diametre = { node_0: maxDistance }

    for node in G.nodes() :
        firstValue = next( iter( diametre.values() ) )
        if max( calculDistance( G, node ).values() ) > firstValue :
            diametre = { node: max( calculDistance( G, node ).values() ) }
        elif max( calculDistance( G, node ).values() ) == firstValue :
            diametre[node] = max( calculDistance( G, node ).values() )

    return diametre