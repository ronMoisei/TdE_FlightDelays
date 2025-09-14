import copy
import networkx as nx

from database.DAO import DAO


# si assume esistano:
# - DAO.getAllRaces() -> list[Race]
# - DAO.getAllRaceNodesClassificati(year:int, minTeams:int, idMapRaces:dict[int,Race]) -> list[Race]
# - DAO.getAllRaceNodesPitstop(year:int,    minTeams:int, idMapRaces:dict[int,Race]) -> list[Race]
# - DAO.getAllEdgesV1_Classificati(idMapRaces:dict[int,Race]) -> list[Arco]
# - DAO.getAllEdgesV1_Pit(idMapRaces:dict[int,Race])         -> list[Arco]
#
# Dove Arco ha campi: u (Race), v (Race), peso (int)

class Model:
    def __init__(self):
        self._graph = nx.Graph()

        # anagrafica + idMap
        self._races = DAO.getAllRaces()
        self._idMapRaces = {r.raceId: r for r in self._races}

        # best path
        self._bestPath: list = []
        self._bestObjFun: int = 0

    # -----------------------------
    # COSTRUZIONE GRAFO
    # -----------------------------
    def buildGraph(self, year: int, minTeams: int, mode: str = "classificati"):
        """
        mode: 'classificati' | 'pit'
        - Vertici: gare dell'anno con >= minTeams scuderie secondo la metrica scelta.
        - Archi: tra gare presenti, peso = # scuderie in comune (calcolato in Python a partire da query semplici).
        """
        self._graph.clear()

        # nodi
        if mode == "classificati":
            nodes = DAO.getAllRaceNodesClassificati(year, minTeams, self._idMapRaces)
        elif mode == "pit":
            nodes = DAO.getAllRaceNodesPitstop(year, minTeams, self._idMapRaces)
        else:
            raise ValueError("mode deve essere 'classificati' o 'pit'")

        self._graph.add_nodes_from(nodes)

        # archi
        if mode == "classificati":
            self.addAllArchiV1_Classificati()
        else:
            self.addAllArchiV1_Pit()

    def addAllArchiV1_Classificati(self):
        """Archi tra gare presenti nel grafo. Peso = # scuderie in comune con ≥1 pilota classificato."""
        allEdges = DAO.getAllEdgesV1_Classificati(self._idMapRaces)
        for e in allEdges:
            if e.u in self._graph and e.v in self._graph and e.peso > 0:
                if self._graph.has_edge(e.u, e.v):
                    self._graph[e.u][e.v]["weight"] += e.peso
                else:
                    self._graph.add_edge(e.u, e.v, weight=e.peso)

    def addAllArchiV1_Pit(self):
        """Archi tra gare presenti nel grafo. Peso = # scuderie in comune che hanno fatto ≥1 pit-stop."""
        allEdges = DAO.getAllEdgesV1_Pit(self._idMapRaces)
        for e in allEdges:
            if e.u in self._graph and e.v in self._graph and e.peso > 0:
                if self._graph.has_edge(e.u, e.v):
                    self._graph[e.u][e.v]["weight"] += e.peso
                else:
                    self._graph.add_edge(e.u, e.v, weight=e.peso)


    def getCamminoOttimo(self, v0, v1, t: int):
        """
        Percorso semplice da v0 a v1 con al più t archi, che massimizza la somma dei pesi.
        v0, v1 sono oggetti Race presenti nel grafo.
        """
        self._bestPath = []
        self._bestObjFun = 0
        self._ricorsione([v0], v1, t)
        return self._bestPath, self._bestObjFun

    def _ricorsione(self, parziale: list, v1, t: int):
        # soluzione candidata
        if parziale[-1] == v1:
            val = self.getObjFun(parziale)
            if val > self._bestObjFun:
                self._bestObjFun = val
                self._bestPath = copy.deepcopy(parziale)

        # limite tratte raggiunto
        if len(parziale) == t + 1:
            return

        # espansione sui vicini non visitati
        ultimo = parziale[-1]
        for n in self._graph.neighbors(ultimo):
            if n not in parziale:
                parziale.append(n)
                self._ricorsione(parziale, v1, t)
                parziale.pop()

    def getObjFun(self, path: list) -> int:
        val = 0
        for i in range(len(path) - 1):
            val += self._graph[path[i]][path[i + 1]]["weight"]
        return val

    def raceLabel(self, r) -> str:
        """Etichetta leggibile per UI."""
        return f"{r.year} R{r.round} - {r.name}"