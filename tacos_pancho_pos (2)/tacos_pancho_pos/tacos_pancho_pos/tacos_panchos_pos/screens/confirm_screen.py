from kivy.uix.screenmanager import Screen
from kivy.lang import Builder
Builder.load_file("kivy_files/order_screen.kv")

class ConfirmScreen(Screen):
    def on_enter(self):
        app = self.manager.app
        self.ids.label_confirm.text = f"¡Pago realizado con éxito!\nID usuario: {app.current_user_id}\nOrden: {app.current_order_id}"
