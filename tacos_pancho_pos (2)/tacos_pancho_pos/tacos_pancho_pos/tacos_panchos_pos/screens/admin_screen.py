from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label

class AdminScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', spacing=10, padding=20)
        
        # Campos para agregar producto
        self.nombre_input = TextInput(hint_text="Nombre del producto")
        self.precio_input = TextInput(hint_text="Precio", input_filter='float')
        self.categoria_input = TextInput(hint_text="Categoría (ej: Tacos, Bebidas)")
        
        btn_agregar = Button(text="Agregar Producto", size_hint_y=None, height=50)
        btn_agregar.bind(on_release=self.agregar_producto)
        
        layout.add_widget(Label(text="Agregar Nuevo Producto", font_size=20))
        layout.add_widget(self.nombre_input)
        layout.add_widget(self.precio_input)
        layout.add_widget(self.categoria_input)
        layout.add_widget(btn_agregar)
        
        self.add_widget(layout)
    
    def agregar_producto(self, instance):
        app = self.manager.app
        nombre = self.nombre_input.text
        precio = float(self.precio_input.text)
        categoria = self.categoria_input.text
        
        # Guardar en la base de datos
        app.db.agregar_producto(nombre, precio, categoria)
        
        # Limpiar campos
        self.nombre_input.text = ""
        self.precio_input.text = ""
        self.categoria_input.text = ""