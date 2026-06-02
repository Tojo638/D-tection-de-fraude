# Analyse de Graphes

Un projet Python pour générer, analyser et visualiser des graphes aléatoires. Il implémente des algorithmes de parcours, des mesures de centralité et de la détection de communautés, en s'appuyant sur NetworkX.

## Fonctionnalités

- Génération de graphes aléatoires avec une probabilité d'arête basée sur le logarithme de n
- Parcours en profondeur (DFS) et en largeur (BFS)
- Calcul des distances minimales par BFS
- Analyse de centralité : centralité par degré et par proximité
- Calcul du diamètre du graphe
- Détection de cliques
- Visualisation sur une seule figure combinant toutes les métriques avec un système de priorité de couleurs

## Structure du projet

```
.
├── main.py              # Point d'entrée
├── generete_graph.py    # Génération du graphe aléatoire
├── parcours.py          # DFS, BFS et calcul des distances
├── centrality.py        # Centralité par degré, par proximité, diamètre
├── community.py         # Détection de cliques
└── visualisation.py     # Visualisation avec Matplotlib
```

## Prérequis

- Python 3.10+
- NetworkX
- Matplotlib

Installation des dépendances :

```bash
pip install networkx matplotlib
```

## Utilisation

```bash
python main.py
```

Le programme demande le nombre de noeuds souhaité (minimum 10), génère le graphe, affiche ses statistiques de base puis ouvre la visualisation.

## Visualisation

Le graphe est affiché dans une seule figure selon le code couleur suivant :

| Couleur     | Signification                                      |
|-------------|----------------------------------------------------|
| Rouge       | Noeud le plus central (centralité par degré)       |
| Or          | Noeuds définissant le diamètre du graphe           |
| Vert/Bleu/Magenta/Cyan/Orange | Noeuds appartenant aux cliques detectées |
| Gris clair  | Tous les autres noeuds                             |
