import flet as ft
from datetime import datetime


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

        # Variabili per salvare le scelte dei Dropdown
        self._choiceDDProdottoA = None
        self._choiceDDProdottoB = None

    def handleAnalizza(self, e):
        """
        Handler per il pulsante "Analizza prodotti".
        Recupera il valore 'x' (clienti minimi), costruisce il grafo nel modello,
        e popola i menu a tendina nella vista.
        """

        pass

    def handleConnessi(self, e):
        """
        Handler per il pulsante "Prodotti Connessi".
        Mostra i vicini del prodotto A, ordinati per peso.
        """
        pass

    def handlePercorso(self, e):
        """
        Handler per il pulsante "Trova percorso".
        Trova un percorso (es. BFS/Dijkstra) tra A e B.
        """

        pass

    def handleCerca(self, e):
        """
        Handler per il pulsante "Cerca correlazione" (Ricorsione).
        Trova il percorso ottimo tra A e B con max 't' tratte.
        """
        pass

    def fillDD(self, allNodes):
        """
        Popola i menu a tendina con i nodi (prodotti) forniti.
        """
        pass

    def pickDdProdottoA(self, e):
        """Salva la scelta del prodotto A."""
        self._choiceDDProdottoA = e.control.data
        print(f"pickDdProdottoA called: {self._choiceDDProdottoA}")
        pass

    def pickDdProdottoB(self, e):
        """Salva la scelta del prodotto B."""
        self._choiceDDProdottoB = e.control.data
        print(f"pickDdProdottoB called: {self._choiceDDProdottoB}")
        pass