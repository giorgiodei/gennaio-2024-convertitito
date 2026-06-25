import flet as ft


class View:
    def __init__(self, page: ft.Page):
        self._page = page
        self._controller = None

        self._dd_anno = ft.Dropdown(label="Anno", width=250)
        self._dd_metodo = ft.Dropdown(label="Metodo", width=250)
        self._txt_s = ft.TextField(label="S", width=250)

        self._btn_crea_grafo = ft.ElevatedButton(text="Crea Grafo", on_click=None, width=200)
        self._btn_prodotti = ft.ElevatedButton(text="Calcola Prodotti Redditizi", on_click=None, width=220)
        self._btn_ricorsione = ft.ElevatedButton(text="Calcola Cammino", on_click=None, width=200)

        self.txt_result = ft.ListView(expand=True, spacing=5, auto_scroll=False)

    def set_controller(self, controller):
        self._controller = controller

    def load_interface(self):
        self._page.title = "Esame 24/01/2024 - Turno Unico"
        self._page.scroll = "adaptive"

        self._btn_crea_grafo.on_click = self._controller.handle_crea_grafo
        self._btn_prodotti.on_click = self._controller.handle_prodotti_redditizi
        self._btn_ricorsione.on_click = self._controller.handle_ricorsione

        self._controller.fill_dd_anni(self._dd_anno)
        self._controller.fill_dd_metodi(self._dd_metodo)

        self._page.add(
            ft.Text("Esame 24/01/2024 - Turno Unico", size=26, weight=ft.FontWeight.BOLD),
            ft.Text("Punto 1 - Creazione grafo"),
            ft.Row([self._dd_anno, self._dd_metodo, self._txt_s, self._btn_crea_grafo], wrap=True),
            ft.Row([self._btn_prodotti], wrap=True),
            ft.Divider(),
            ft.Text("Punto 2 - Ricorsione"),
            ft.Row([self._btn_ricorsione], wrap=True),
            ft.Divider(),
            self.txt_result,
        )
        self.update_page()

    def update_page(self):
        self._page.update()

    def create_alert(self, message):
        self._page.snack_bar = ft.SnackBar(ft.Text(message))
        self._page.snack_bar.open = True
        self.update_page()
