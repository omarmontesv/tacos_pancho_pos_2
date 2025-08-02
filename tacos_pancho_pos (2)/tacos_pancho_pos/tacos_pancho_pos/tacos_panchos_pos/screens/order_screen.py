from kivy.uix.screenmanager import Screen
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.metrics import dp
from kivy.graphics import Color, Rectangle, RoundedRectangle, Line
from kivy.app import App

class OrderScreen(Screen):
    def select_mesa(self):
        content = BoxLayout(orientation='vertical', spacing=dp(15), padding=dp(20))
        with content.canvas.before:
            Color(1, 1, 1, 0.98)
            RoundedRectangle(size=content.size, pos=content.pos, radius=[dp(25),])
            Color(0.8, 0.8, 0.8, 1)
            Line(width=1.2, rounded_rectangle=[content.x, content.y, content.width, content.height, dp(25)])
        
        # Campos para mesa
        mesa_layout = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(70))
        mesa_layout.add_widget(Label(text="Número de mesa:", font_size='18sp', color=(0.3, 0.3, 0.3, 1)))
        self.mesa_input = TextInput(
            hint_text='Ej: 5', 
            input_filter='int',
            multiline=False,
            font_size='18sp',
            size_hint_y=None,
            height=dp(50)
        )
        mesa_layout.add_widget(self.mesa_input)
        content.add_widget(mesa_layout)
        
        # Campo nombre
        nombre_layout = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(70))
        nombre_layout.add_widget(Label(text="Nombre del cliente:", font_size='18sp', color=(0.3, 0.3, 0.3, 1)))
        self.nombre_input = TextInput(
            hint_text='Ej: Juan Pérez',
            multiline=False,
            font_size='18sp',
            size_hint_y=None,
            height=dp(50))
        nombre_layout.add_widget(self.nombre_input)
        content.add_widget(nombre_layout)
        
        # Botones
        btn_layout = BoxLayout(size_hint_y=None, height=dp(60), spacing=dp(20))
        btn_cancel = Button(text="Cancelar", background_color=(0.8, 0.3, 0.3, 1))
        btn_cancel.bind(on_release=lambda x: popup.dismiss())
        
        btn_confirm = Button(text="Confirmar", background_color=(0.2, 0.7, 0.2, 1))
        btn_confirm.bind(on_release=lambda x: self.confirmar_mesa())
        
        btn_layout.add_widget(btn_cancel)
        btn_layout.add_widget(btn_confirm)
        content.add_widget(btn_layout)
        
        popup = Popup(
            title="Datos Mesa",
            content=content,
            size_hint=(0.85, 0.6),
            auto_dismiss=False
        )
        self._popup = popup  # Guardar referencia
        popup.open()

    def select_llevar(self):
        content = BoxLayout(orientation='vertical', spacing=dp(15), padding=dp(20))
        with content.canvas.before:
            Color(1, 1, 1, 0.98)
            RoundedRectangle(size=content.size, pos=content.pos, radius=[dp(25),])
            Color(0.8, 0.8, 0.8, 1)
            Line(width=1.2, rounded_rectangle=[content.x, content.y, content.width, content.height, dp(25)])
        
        # Campo nombre
        nombre_layout = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(70))
        nombre_layout.add_widget(Label(text="Nombre del cliente:", font_size='18sp', color=(0.3, 0.3, 0.3, 1)))
        self.nombre_llevar_input = TextInput(
            hint_text='Ej: Juan Pérez',
            multiline=False,
            font_size='18sp',
            size_hint_y=None,
            height=dp(50))
        nombre_layout.add_widget(self.nombre_llevar_input)
        content.add_widget(nombre_layout)
        
        # Botones
        btn_layout = BoxLayout(size_hint_y=None, height=dp(60), spacing=dp(20))
        btn_cancel = Button(text="Cancelar", background_color=(0.8, 0.3, 0.3, 1))
        btn_cancel.bind(on_release=lambda x: popup.dismiss())
        
        btn_confirm = Button(text="Confirmar", background_color=(0.9, 0.5, 0.2, 1))
        btn_confirm.bind(on_release=lambda x: self.confirmar_llevar())
        
        btn_layout.add_widget(btn_cancel)
        btn_layout.add_widget(btn_confirm)
        content.add_widget(btn_layout)
        
        popup = Popup(
            title="Para Llevar",
            content=content,
            size_hint=(0.85, 0.5),
            auto_dismiss=False
        )
        self._popup = popup  # Guardar referencia
        popup.open()

    def confirmar_mesa(self):
        nombre = self.nombre_input.text.strip()
        mesa = self.mesa_input.text.strip()
        
        if not nombre or not mesa:
            self.show_popup("Error", "Debes ingresar ambos campos")
            return
        
        try:
            # Tu lógica de negocio aquí
            print(f"Mesa: {mesa}, Cliente: {nombre}")
            self._popup.dismiss()
            self.manager.current = "menu_screen"
        except Exception as e:
            self.show_popup("Error", str(e))

    def confirmar_llevar(self):
        nombre = self.nombre_llevar_input.text.strip()
        
        if not nombre:
            self.show_popup("Error", "Debes ingresar un nombre")
            return
        
        try:
            # Tu lógica de negocio aquí
            print(f"Cliente: {nombre}")
            self._popup.dismiss()
            self.manager.current = "menu_screen"
        except Exception as e:
            self.show_popup("Error", str(e))

    def show_popup(self, title, message):
        content = BoxLayout(orientation='vertical', padding=10)
        content.add_widget(Label(text=message))
        
        btn = Button(text="OK", size_hint_y=None, height=50)
        popup = Popup(title=title, content=content, size_hint=(0.7, 0.3))
        btn.bind(on_release=popup.dismiss)
        content.add_widget(btn)
        
        popup.open()