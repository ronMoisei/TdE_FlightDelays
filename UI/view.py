import flet as ft

class View():
    def __init__(self, page: ft.Page):
        self._page = page
        self._page.title = "TdP 2025 – F1 Graph"
        self._page.horizontal_alignment = "CENTER"
        self._page.theme_mode = ft.ThemeMode.LIGHT
        self._controller = None
        self._title = None

    def load_interface(self):
        # titolo
        self._title = ft.Text("Formula 1 — Gare, scuderie e grafi", color="blue", size=22)
        self._page.controls.append(self._title)

        # ROW 1: parametri grafo
        self._txtAnno = ft.TextField(label="Anno stagione (es. 2009)", width=240)
        self._txtMinTeams = ft.TextField(label="Min scuderie (X)", width=200)
        self._ddMode = ft.Dropdown(
            label="Metrica vertici",
            options=[
                ft.dropdown.Option("classificati", "classificati"),
                ft.dropdown.Option("pit", "pit"),
            ],
            value="classificati",
            width=220,
        )
        self._btnAnalizza = ft.ElevatedButton(text="Analizza stagione", on_click=self._controller.handleAnalizza)
        row1 = ft.Row(
            [self._txtAnno, self._txtMinTeams, self._ddMode, self._btnAnalizza],
            alignment=ft.MainAxisAlignment.CENTER
        )

        # ROW 2: scelta gara e vicini
        self._ddGaraP = ft.Dropdown(label="Gara di partenza", width=360)
        self._btnConnessi = ft.ElevatedButton(text="Gare connesse", on_click=self._controller.handleConnessi)
        row2 = ft.Row(
            [self._ddGaraP, self._btnConnessi],
            alignment=ft.MainAxisAlignment.CENTER
        )

        # ROW 3: destinazione e ricerca percorso
        self._ddGaraD = ft.Dropdown(label="Gara di destinazione", width=360)
        self._txtInTratteMax = ft.TextField(label="N tratte max (T)", width=200)
        self._btnCerca = ft.ElevatedButton(text="Cerca itinerario", on_click=self._controller.handleCerca)
        row3 = ft.Row(
            [self._ddGaraD, self._txtInTratteMax, self._btnCerca],
            alignment=ft.MainAxisAlignment.CENTER
        )

        self._page.add(row1, row2, row3)

        # area risultati
        self.txt_result = ft.ListView(expand=1, spacing=10, padding=20, auto_scroll=True)
        self._page.controls.append(self.txt_result)
        self._page.update()

    @property
    def controller(self):
        return self._controller

    @controller.setter
    def controller(self, controller):
        self._controller = controller

    def set_controller(self, controller):
        self._controller = controller

    def create_alert(self, message):
        dlg = ft.AlertDialog(title=ft.Text(message))
        self._page.dialog = dlg
        dlg.open = True
        self._page.update()

    def update_page(self):
        self._page.update()
