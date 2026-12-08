import networkx as nx
from database.dao import DAO
from collections import deque


class Model:
    def __init__(self):
        self.G = nx.Graph()
        # TODO
        self._stazioni = None  # dizionario {id: Stazione}
        self._tratte = None  # lista di Tratta

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G.clear()
        self._stazioni = DAO.get_all_stazioni()
        self._tratte = DAO.get_tratte_fino_anno(year)

        # add_edge aggiunge automaticamente i nodi: restano solo le stazioni con almeno una tratta
        for t in self._tratte:
            s1 = self._stazioni[t.id_stazione1]
            s2 = self._stazioni[t.id_stazione2]
            self.G.add_edge(s1, s2)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return sorted(self.G.nodes(), key=lambda s: s.id)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.
        """

        # TODO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_recursive(start)
        c = self.get_reachable_iterative(start)

        # confronto tra le tecniche: devono produrre lo stesso insieme di stazioni
        print(f"BFS tree: {len(a)} | DFS ricorsiva: {len(b)} | iterativo: {len(c)}")
        print("Risultati coincidenti:", set(a) == set(b) == set(c))

        return a

    def get_reachable_bfs_tree(self, start):
        """Tecnica 1: metodo NetworkX bfs_tree()."""
        tree = nx.bfs_tree(self.G, start)
        nodes = list(tree.nodes())
        nodes.remove(start)
        return nodes

    def get_reachable_dfs_tree(self, start):
        """Variante con il metodo NetworkX dfs_tree()."""
        tree = nx.dfs_tree(self.G, start)
        nodes = list(tree.nodes())
        nodes.remove(start)
        return nodes

    def get_reachable_recursive(self, start):
        """Tecnica 2: algoritmo ricorsivo DFS."""
        visitati = set()
        self._dfs(start, visitati)
        visitati.remove(start)
        return list(visitati)

    def _dfs(self, nodo, visitati):
        visitati.add(nodo)
        for vicino in self.G.neighbors(nodo):
            if vicino not in visitati:
                self._dfs(vicino, visitati)

    def get_reachable_iterative(self, start):
        """Tecnica 3: algoritmo iterativo con liste `visitati` e `da_visitare`."""
        visitati = {start}
        da_visitare = deque([start])
        while da_visitare:
            nodo = da_visitare.popleft()
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    visitati.add(vicino)
                    da_visitare.append(vicino)
        visitati.remove(start)
        return list(visitati)
