import flet as ft
from datetime import datetime

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model
        self._raceStart = None
        self._raceEnd = None

    # PUNTO 1.a-b: build grafo
    def handleAnalizza(self, e):
        yearTxt = self._view._txtAnno.value
        xTxt = self._view._txtMinTeams.value
        mode = getattr(self._view, "_ddMode", None)
        modeVal = mode.value if mode and mode.value in ("classificati", "pit") else "classificati"

        if not yearTxt or not xTxt:
            return self._msg("Inserire anno e minimo scuderie.")
        try:
            year = int(yearTxt); x = int(xTxt)
        except ValueError:
            return self._msg("Anno e X devono essere interi.")
        if x <= 0:
            return self._msg("X deve essere > 0.")

        self._model.buildGraph(year, x, modeVal)

        # populate dropdowns direttamente dai nodi del grafo
        self._view._ddGaraP.options.clear()
        self._view._ddGaraD.options.clear()
        self.fillDD(sorted(self._model._graph.nodes, key=lambda r: r.round))

        nN = self._model._graph.number_of_nodes()
        nE = self._model._graph.number_of_edges()
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls += [
            ft.Text(f"Grafo creato [{modeVal}] - anno {year}"),
            ft.Text(f"Nodi: {nN}"),
            ft.Text(f"Archi: {nE}"),
        ]
        self._view.update_page()

    # PUNTO 1.c-d: gare adiacenti ordinate per peso
    def handleConnessi(self, e):
        if self._raceStart is None:
            return self._msg("Selezionare una gara dal menù.")
        vicini = self._model.getAdiacentiRace(self._raceStart)  # [(Race, peso)]
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(
            ft.Text(f"Gare connesse a {self._model.raceLabel(self._raceStart)} (peso decrescente):")
        )
        for r, w in vicini:
            self._view.txt_result.controls.append(ft.Text(f"{self._model.raceLabel(r)} — peso: {w}"))
        self._view.update_page()

    # Ricerca percorso ottimo (punto 2)
    def handleCerca(self, e):
        if self._raceStart is None:
            return self._msg("Selezionare la gara di partenza.")
        if self._raceEnd is None:
            return self._msg("Selezionare la gara di destinazione.")
        try:
            t = int(self._view._txtInTratteMax.value)
        except Exception:
            return self._msg("Inserire T valido.")

        tic = datetime.now()
        path, score = self._model.getCamminoOttimo(self._raceStart, self._raceEnd, t)
        self._view.txt_result.controls.clear()
        if not path:
            self._view.txt_result.controls.append(
                ft.Text(f"Nessun cammino fra {self._model.raceLabel(self._raceStart)} "
                        f"e {self._model.raceLabel(self._raceEnd)}"))
        else:
            self._view.txt_result.controls.append(
                ft.Text(f"Percorso ottimo ({len(path)-1} tratte, score {score}):"))
            for r in path:
                self._view.txt_result.controls.append(ft.Text(self._model.raceLabel(r)))
        self._view.txt_result.controls.append(ft.Text(f"Tempo: {datetime.now() - tic}"))
        self._view.update_page()

    # ---- helper UI ----
    def fillDD(self, races):
        for r in races:
            label = self._model.raceLabel(r)
            self._view._ddGaraP.options.append(
                ft.dropdown.Option(data=r, key=label, on_click=self.pickStart))
            self._view._ddGaraD.options.append(
                ft.dropdown.Option(data=r, key=label, on_click=self.pickEnd))

    def pickStart(self, e):
        self._raceStart = e.control.data

    def pickEnd(self, e):
        self._raceEnd = e.control.data

    def _msg(self, text):
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(text))
        self._view.update_page()
