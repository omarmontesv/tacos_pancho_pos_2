from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.image import AsyncImage
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.graphics import Color, Rectangle
from kivy.app import App

Builder.load_file("kivy_files/menu_screen.kv")

class MenuScreen(Screen):
    def mostrar_categoria(self, categoria):
        self.ids.productos_box.clear_widgets()
        app = App.get_running_app()
        
        # Base de datos por categoría (mejorada)
        productos = {
            "Tacos": [
                {"id": 1, "nombre": "Taco al Pastor", "precio": 25.50, "imagen": "pastor.jpg"},
                {"id": 2, "nombre": "Taco de Bistec", "precio": 28.00, "imagen": "bistec.jpg"},
                {"id": 3, "nombre": "Quesadilla", "precio": 30.00, "imagen": "gringadoble.jpg"}
            ],
            "Bebidas": [
                {"id": 4, "nombre": "Agua de Horchata", "precio": 18.00, "imagen": "Aguahorchata.jpg"},
                {"id": 5, "nombre": "Refresco", "precio": 15.00, "imagen": "refresco.jpg"},
                {"id": 6, "nombre": "Cerveza", "precio": 35.00, "imagen": "cerveza.jpg"}
            ]
        }

        if categoria not in productos:
            self.ids.productos_box.add_widget(Label(text="Categoría no disponible"))
            return

        for producto in productos[categoria]:
            # Layout del producto
            box = BoxLayout(
                orientation='horizontal',
                size_hint_y=None,
                height=dp(100),
                spacing=dp(10),
                padding=dp(10)
            )
            
            with box.canvas.before:
                Color(0.9, 0.9, 0.9, 1)
                box.rect = Rectangle(pos=box.pos, size=box.size)
            
            box.bind(
                pos=lambda obj, *args: setattr(obj.rect, 'pos', obj.pos),
                size=lambda obj, *args: setattr(obj.rect, 'size', obj.size)
            )

            # Imagen
            try:
                img = AsyncImage(
                    source=f"images/{producto['imagen']}",
                    size_hint_x=0.2,
                    pos_hint={'center_y': 0.5}
                )
            except:
                img = Label(text="[Imagen no disponible]")

            # Información
            info_box = BoxLayout(orientation='vertical', spacing=dp(5))
            info_box.add_widget(Label(
                text=producto['nombre'],
                font_size='18sp',
                bold=True,
                halign='left',
                color=(0, 0, 0, 1)
            ))
            info_box.add_widget(Label(
                text=f"${producto['precio']:.2f}",
                font_size='16sp',
                color=(0, 0.6, 0, 1)
            ))

            # Botón para agregar
            btn_agregar = Button(
                text="Agregar",
                size_hint_x=0.3,
                background_color=(0, 0.7, 0, 1),
                background_normal=''
            )
            btn_agregar.bind(
                on_release=lambda btn, p=producto: self.agregar_al_carrito(p)
            )

            # Ensamblar
            box.add_widget(img)
            box.add_widget(info_box)
            box.add_widget(btn_agregar)
            self.ids.productos_box.add_widget(box)

    def agregar_al_carrito(self, producto):
        app = App.get_running_app()
        app.agregar_al_carrito(producto)
        print(f"Producto agregado: {producto['nombre']}")  # Debug

    def ver_carrito_screen(self):
        app = App.get_running_app()
        print("DEBUG - Carrito antes de abrir:", app.carrito)  # Para verificar
        self.manager.current = 'carrito_screen'
    # No llames a actualizar_carrito() manualmente