from kivy.app import App
from kivy.uix.screenmanager import ScreenManager
from kivy.properties import ObjectProperty
from database import Database

# Importar pantallas
from screens.login_screen import LoginScreen
from screens.register_screen import RegisterScreen
from screens.order_screen import OrderScreen
from screens.menu_screen import MenuScreen
from screens.carrito_screen import CarritoScreen
from screens.pago_screen import PagoScreen
from screens.confirm_screen import ConfirmScreen
from screens.admin_screen import AdminScreen

class TacosPanchoApp(App):
    db = ObjectProperty(None)
    current_user_id = ObjectProperty(None)
    current_order_id = ObjectProperty(None)
    carrito = ObjectProperty([])  # Nueva propiedad para el carrito

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.db = Database()
        self.current_user_id = None
        self.current_order_id = None
        self.carrito = []  # Inicializamos el carrito vacío

    def build(self):
        sm = ScreenManager()
        sm.app = self

        # Agregar pantallas (eliminé el duplicado de MenuScreen)
        sm.add_widget(LoginScreen(name="login_screen"))
        sm.add_widget(RegisterScreen(name="register_screen"))
        sm.add_widget(OrderScreen(name="order_screen"))
        sm.add_widget(MenuScreen(name="menu_screen"))
        sm.add_widget(CarritoScreen(name="carrito_screen"))
        sm.add_widget(PagoScreen(name="pago_screen"))
        sm.add_widget(ConfirmScreen(name="confirm_screen"))
        sm.add_widget(AdminScreen(name="admin_screen"))  # Nombre consistente

        return sm

    def agregar_al_carrito(self, producto):
        """Función global para agregar productos al carrito"""
        self.carrito.append(producto)
        print(f"Producto agregado: {producto['nombre']}")  # Debug

    def vaciar_carrito(self):
        """Vacía el carrito después del pago"""
        self.carrito = []

if __name__ == '__main__':
    TacosPanchoApp().run()