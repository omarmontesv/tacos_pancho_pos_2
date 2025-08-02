from kivy.uix.screenmanager import Screen
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.app import App

Builder.load_file("kivy_files/carrito_screen.kv")

class CarritoScreen(Screen):
    def on_enter(self, *args):
        print("DEBUG - Entrando a CarritoScreen")
        self.actualizar_carrito()

    def actualizar_carrito(self):
        """Actualiza la visualización del carrito con imágenes"""
        self.ids.carrito_container.clear_widgets()
        app = App.get_running_app()
        
        if not app.carrito:
            self.ids.carrito_container.add_widget(
                Label(text="El carrito está vacío", font_size='18sp', color=(0,0,0,1))
            )
            self.ids.total_label.text = "Total: $0.00"
            return
            
        total = 0
        
        for producto in app.carrito:
            item_box = BoxLayout(
                size_hint_y=None,
                height=dp(100),  # Más alto para las imágenes
                spacing=dp(10)
            )
            
            # Imagen del producto
            img = Image(
                source=producto.get('imagen', 'images/placeholder.png'),
                size_hint_x=0.3,
                allow_stretch=True,
                keep_ratio=True
            )
            item_box.add_widget(img)
            
            # Información del producto
            item_box.add_widget(Label(
                text=f"{producto['nombre']}\n${producto['precio']:.2f}",
                size_hint_x=0.5,
                halign='left',
                font_size='16sp',
                color=(0,0,0,1)
            ))
            
            # Botón eliminar
            btn_eliminar = Button(
                text='Eliminar',
                size_hint_x=0.2,
                background_color=(0.8,0.2,0.2,1),
                background_normal='',
                color=(1,1,1,1)
            )
            btn_eliminar.bind(
                on_release=lambda btn, p=producto: self.eliminar_producto(p)
            )
            item_box.add_widget(btn_eliminar)
            
            self.ids.carrito_container.add_widget(item_box)
            total += producto['precio']
        
        self.ids.total_label.text = f"Total: ${total:.2f}"

    def eliminar_producto(self, producto):
        app = App.get_running_app()
        if producto in app.carrito:
            app.carrito.remove(producto)
            self.actualizar_carrito()

    def procesar_pago(self):
        app = App.get_running_app()
        
        if not app.carrito:
            self.mostrar_popup("Error", "El carrito está vacío")
            return
        
        try:
            self.manager.current = 'pago_screen'
            print(f"DEBUG - Productos en carrito: {app.carrito}")
            print(f"DEBUG - Total: ${sum(p['precio'] for p in app.carrito):.2f}")
            
            self.mostrar_popup(
                "Pago Exitoso", 
                f"¡Gracias por tu compra!\nTotal: ${sum(p['precio'] for p in app.carrito):.2f}"
            )
            
            app.vaciar_carrito()
            print("DEBUG - Carrito vaciado")
            self.manager.current = 'menu_screen'
            
        except Exception as e:
            print(f"ERROR en pago: {str(e)}")
            self.mostrar_popup("Error", f"No se pudo procesar el pago:\n{str(e)}")
            self.manager.current = 'carrito_screen'

    def mostrar_popup(self, titulo, mensaje):
        content = BoxLayout(orientation='vertical', padding=dp(10))
        content.add_widget(Label(text=mensaje))
        
        btn_cerrar = Button(
            text='Cerrar',
            size_hint_y=None,
            height=dp(50)
        )
        content.add_widget(btn_cerrar)
        
        popup = Popup(
            title=titulo,
            content=content,
            size_hint=(0.8, 0.5)
        )
        btn_cerrar.bind(on_release=popup.dismiss)
        popup.open()

    def volver_menu(self):
        print("DEBUG - Volviendo al menú principal")
        self.manager.current = 'menu_screen'