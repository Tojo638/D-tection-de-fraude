import networkx as nx
import matplotlib.pyplot as plt
from centrality import centreParDegree, chercheDiametre
from community import chercheCliques

def visualisation(G: nx.Graph):
    """Affiche le graphe sur une seule figure en combinant le Centre, le Diamètre et les 5 premières Cliques selon une règle de priorité."""
    
    print("Calcul des métriques pour la visualisation unique...")
    
    # 1. Récupération des données
    centres = list(centreParDegree(G).keys())
    noeuds_diametre = list(chercheDiametre(G).keys())
    cliques = chercheCliques(G)
    
    # Palette de 5 couleurs distinctes pour les 5 premières cliques
    couleurs_cliques_disponibles = ["green", "blue", "magenta", "cyan", "orange"]
    
    # Dictionnaire pour associer chaque nœud des 5 premières cliques à sa couleur
    dict_couleurs_cliques = {}
    for i, clique in enumerate(cliques[:4]): # On garde de la place pour les autres couleurs
        couleur_de_la_clique = couleurs_cliques_disponibles[i]
        for node in clique:
            if node not in dict_couleurs_cliques:
                dict_couleurs_cliques[node] = couleur_de_la_clique

    # Calcul des positions des nœuds
    pos = nx.spring_layout(G, seed=42) 
    
    # Configuration de la figure unique
    plt.figure(figsize=(12, 10))
    
    # Listes pour stocker les propriétés graphiques de chaque nœud
    node_colors = []
    node_sizes = []
    
    # Application de la hiérarchie de couleurs et tailles
    for node in G.nodes():
        # --- RÈGLE DE PRIORITÉ POUR LA COULEUR ET LA TAILLE ---
        if node in centres:
            node_colors.append("red")        # Rouge pour le Centre
            node_sizes.append(900)           # Taille augmentée pour le Centre
        elif node in noeuds_diametre:
            node_colors.append("gold")       # Jaune/Or pour le Diamètre
            node_sizes.append(400)           # Taille légèrement augmentée
        elif node in dict_couleurs_cliques:
            node_colors.append(dict_couleurs_cliques[node]) # Couleur de sa clique
            node_sizes.append(300)
        else:
            node_colors.append("lightgray")  # Gris pour le reste du graphe
            node_sizes.append(300)
            
    # 2. Dessin des nœuds et des arêtes
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=node_sizes)
    nx.draw_networkx_edges(G, pos, alpha=0.4)
    
    # 3. Dessin des étiquettes (Textes) avec modification de la police du diamètre
    labels_normaux = {n: n for n in G.nodes() if n not in noeuds_diametre}
    labels_diametre = {n: n for n in noeuds_diametre}
    
    # Police normale (Noire) pour les nœuds classiques et les centres
    nx.draw_networkx_labels(G, pos, labels=labels_normaux, font_color="black", font_size=8, font_weight="bold")
    
    # POLICE MODIFIÉE POUR LE DIAMÈTRE (Rouge foncé, plus grande et très visible)
    nx.draw_networkx_labels(G, pos, labels=labels_diametre, font_color="darkred", font_size=11, font_weight="bold")
    
    # Titre et Légende textuelle pour s'y retrouver
    nb_cliques = min(5, len(cliques))
    plt.title(f"Visualisation Unique du Graphe\n"
              f"• RED (Gros nœud) = Centre du graphe\n"
              f"• GOLD (Police Rouge Foncé) = Diamètre du graphe\n"
              f"• AUTRES COULEURS = Les {nb_cliques} premières cliques détectées", 
              loc='left', fontsize=10, fontweight='medium')
    
    plt.axis('off')
    plt.tight_layout()
    plt.show()