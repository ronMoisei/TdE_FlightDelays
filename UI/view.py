import flet as ft


class View(ft.UserControl):
    def __init__(self, page: ft.Page):
        super().__init__()
        # page stuff
        self._page = page
        self._page.title = "Product Correlation Manager"  # Modificato
        self._page.horizontal_alignment = 'CENTER'
        self._page.theme_mode = ft.ThemeMode.LIGHT
        # controller (it is not initialized. Must be initialized in the main, after the controller is created)
        self._controller = None

        # graphical elements
        self._title = None
        self._txtInCMin = None
        self._btnAnalizza = None
        self._ddProdottoA = None  # Modificato
        self._btnConnessi = None
        self._ddProdottoB = None  # Modificato
        self._txtInTratteMax = None
        self._btnPercorso = None
        self._btnCerca = None
        self.txt_result = None

    def load_interface(self):
        # title
        self._title = ft.Text("Product Correlation Manager", color="blue", size=24)  # Modificato
        self._page.controls.append(self._title)

        # ROW1
        self._txtInCMin = ft.TextField(label="N Clienti min")
        self._btnAnalizza = ft.ElevatedButton(text="Analizza prodotti",
                                              on_click=self._controller.handleAnalizza)
        row1 = ft.Row([
            ft.Container(None, width=250),
            ft.Container(self._txtInCMin, width=250),
            ft.Container(self._btnAnalizza, width=250)
        ], alignment=ft.MainAxisAlignment.CENTER)

        # ROW2
        # Rinominata la variabile
        self._ddProdottoA = ft.Dropdown(label="Prodotto A")
        self._btnConnessi = ft.ElevatedButton(text="Prodotti Connessi",
                                              on_click=self._controller.handleConnessi)
        row2 = ft.Row([
            ft.Container(None, width=250),
            ft.Container(self._ddProdottoA, width=250),  # Modificato
            ft.Container(self._btnConnessi, width=250)
        ], alignment=ft.MainAxisAlignment.CENTER)

        # ROW3
        # Rinominata la variabile
        self._ddProdottoB = ft.Dropdown(label="Prodotto B")
        self._txtInTratteMax = ft.TextField(label="N Tratte max")
        self._btnPercorso = ft.ElevatedButton(text="Trova percorso",
                                              on_click=self._controller.handlePercorso)
        self._btnCerca = ft.ElevatedButton(text="Cerca correlazione",
                                           on_click=self._controller.handleCerca)
        row3 = ft.Row([
            ft.Container(self._ddProdottoB, width=250),  # Modificato
            ft.Container(self._txtInTratteMax, width=250),
            ft.Container(self._btnPercorso, width=250),
            ft.Container(self._btnCerca, width=250)
        ], alignment=ft.MainAxisAlignment.CENTER)

        self._page.add(row1, row2, row3)
        # List View where the reply is printed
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