from kivy.uix.screenmanager import Screen
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.lang import Builder
Builder.load_file("kivy_files/order_screen.kv")

class PagoScreen(Screen):
    def pagar(self, tipo):
        app = self.manager.app
        db = app.db
        total = db.obtener_total(app.current_order_id)
        metodo_id = db.obtener_metodo_pago_id(tipo)
        db.insertar_pago(app.current_order_id, metodo_id, total)
        self.manager.current = "confirm_screen"
