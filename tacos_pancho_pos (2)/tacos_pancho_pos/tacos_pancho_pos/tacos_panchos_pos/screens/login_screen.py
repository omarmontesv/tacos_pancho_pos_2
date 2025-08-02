from kivy.uix.screenmanager import Screen
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.lang import Builder

Builder.load_file("kivy_files/login_screen.kv")

class LoginScreen(Screen):
    def login(self):
        user_id = self.ids.user_id.text.strip()
        password = self.ids.password.text.strip()
        if not user_id or not password:
            self.show_popup("Campos vacíos", "Por favor ingresa tus datos.")
            return
        
        app = self.manager.app
        db = app.db
        user = db.login_user(user_id, password)
        if user:
            app.current_user_id = user[0]
            self.manager.current = "order_screen"
        else:
            self.show_popup("Error", "ID o contraseña incorrectos.")

    def go_to_register(self):
        self.manager.current = "register_screen"

    def show_popup(self, title, msg):
        popup = Popup(title=title, content=Label(text=msg), size_hint=(0.8, 0.4))
        popup.open()
