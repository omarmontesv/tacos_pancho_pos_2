from kivy.uix.screenmanager import Screen
from kivy.uix.popup import Popup
from kivy.uix.label import Label
import mysql.connector
from mysql.connector import Error
import datetime
from kivy.lang import Builder
Builder.load_file("kivy_files/register_screen.kv")

class RegisterScreen(Screen):

    def registrar_usuario(self):
        # Obtener datos de los TextInput
        nombre = self.ids.nombre.text.strip()
        apellido_p = self.ids.apellido_p.text.strip()
        apellido_m = self.ids.apellido_m.text.strip()
        telefono = self.ids.telefono.text.strip()
        telefono_emergencia = self.ids.telefono_emergencia.text.strip()
        correo = self.ids.correo.text.strip()
        direccion = self.ids.direccion.text.strip()
        fecha_nacimiento = self.ids.fecha_nacimiento.text.strip()
        password = self.ids.password.text.strip()

        # Validar campos vacíos
        if not all([nombre, apellido_p, apellido_m, telefono, telefono_emergencia,
                    correo, direccion, fecha_nacimiento, password]):
            self.mostrar_popup("Error", "Por favor llena todos los campos.")
            return

        # Validar formato fecha (dd-mm-yyyy)
        try:
            fecha_obj = datetime.datetime.strptime(fecha_nacimiento, "%d-%m-%Y").date()
        except ValueError:
            self.mostrar_popup("Error", "La fecha debe tener formato dd-mm-yyyy.")
            return

        # Conectar y guardar en BD
        try:
            conexion = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Jagg240301!",  # Cambia según tu configuración
                database="taqueria_app"
            )
            cursor = conexion.cursor()

            sql = """INSERT INTO usuario 
                    (nombre_usuario, apellidoP_usuario, apellidoM_usuario, telefono, telefono_emergencia, correo_electronico, direccion, fecha_nacimiento, password)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"""
            valores = (nombre, apellido_p, apellido_m, telefono, telefono_emergencia, correo, direccion, fecha_obj, password)

            cursor.execute(sql, valores)
            conexion.commit()

            usuario_id = cursor.lastrowid

            self.mostrar_popup("Éxito", f"Usuario registrado correctamente.\nSu ID es: {usuario_id}")
            self.limpiar_campos()

        except Error as e:
            self.mostrar_popup("Error", f"No se pudo registrar usuario.\n{str(e)}")

        finally:
            if conexion.is_connected():
                cursor.close()
                conexion.close()

    def mostrar_popup(self, titulo, mensaje):
        popup = Popup(title=titulo,
                      content=Label(text=mensaje),
                      size_hint=(0.6, 0.4))
        popup.open()

    def limpiar_campos(self):
        self.ids.nombre.text = ""
        self.ids.apellido_p.text = ""
        self.ids.apellido_m.text = ""
        self.ids.telefono.text = ""
        self.ids.telefono_emergencia.text = ""
        self.ids.correo.text = ""
        self.ids.direccion.text = ""
        self.ids.fecha_nacimiento.text = ""
        self.ids.password.text = ""
