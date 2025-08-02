import mysql.connector

class Database:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Jagg240301!",  # Ajusta si tu contraseña es diferente
            database="taqueria_app"
        )
        self.cursor = self.conn.cursor()

    # ---------------- USUARIOS ----------------

    def register_user(self, datos):
        sql = """
        INSERT INTO usuario (nombre_usuario, apellidoP_usuario, apellidoM_usuario,
        telefono, telefono_emergencia, correo_electronico, direccion, fecha_nacimiento, password)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        self.cursor.execute(sql, datos)
        self.conn.commit()
        return self.cursor.lastrowid

    def login_user(self, user_id, password):
        sql = "SELECT * FROM usuario WHERE id = %s AND password = %s"
        self.cursor.execute(sql, (user_id, password))
        return self.cursor.fetchone()

    # ---------------- MESA / CLIENTE / ORDEN ----------------

    def obtener_mesa_por_numero(self, numero):
        sql = "SELECT id FROM mesa WHERE numero = %s"
        self.cursor.execute(sql, (numero,))
        resultado = self.cursor.fetchone()
        return resultado[0] if resultado else None

    def insert_mesa(self, numero, usuario_id):
        mesa_id_existente = self.obtener_mesa_por_numero(numero)
        if mesa_id_existente:
            return mesa_id_existente

        sql = "INSERT INTO mesa (numero, usuario_id) VALUES (%s, %s)"
        self.cursor.execute(sql, (numero, usuario_id))
        self.conn.commit()
        return self.cursor.lastrowid

    def insert_cliente(self, nombre, telefono, mesa_id):
        sql = "INSERT INTO cliente (nombre, telefono, mesa_id) VALUES (%s, %s, %s)"
        self.cursor.execute(sql, (nombre, telefono, mesa_id))
        self.conn.commit()
        return self.cursor.lastrowid

    def insert_orden(self, tipo, mesa_id, cliente_id, usuario_id):
        sql = """
        INSERT INTO orden (tipo, mesa_id, cliente_id, usuario_id)
        VALUES (%s, %s, %s, %s)
        """
        self.cursor.execute(sql, (tipo, mesa_id, cliente_id, usuario_id))
        self.conn.commit()
        return self.cursor.lastrowid

    # ---------------- PRODUCTOS ----------------

    def obtener_productos_por_categoria(self, categoria):
        sql = "SELECT * FROM productos WHERE categoria = %s AND disponible = TRUE"
        self.cursor.execute(sql, (categoria,))
        return self.cursor.fetchall()

    # ---------------- CARRITO ----------------

    def agregar_carrito(self, orden_id, producto_id, precio):
        try:
            cursor = self.conn.cursor()
            # Verificar si el producto ya está en el carrito
            cursor.execute("SELECT cantidad FROM carrito WHERE orden_id = %s AND producto_id = %s", 
                         (orden_id, producto_id))
            resultado = cursor.fetchone()
            
            if resultado:
                # Actualizar cantidad si ya existe
                nueva_cantidad = resultado[0] + 1
                cursor.execute("UPDATE carrito SET cantidad = %s WHERE orden_id = %s AND producto_id = %s",
                             (nueva_cantidad, orden_id, producto_id))
            else:
                # Insertar nuevo item
                cursor.execute("INSERT INTO carrito (orden_id, producto_id, precio, cantidad) VALUES (%s, %s, %s, 1)",
                             (orden_id, producto_id, precio))
            
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error al agregar al carrito: {e}")
            return False

    def quitar_carrito(self, orden_id, producto_id):
        try:
            cursor = self.conn.cursor()
            # Verificar cantidad actual
            cursor.execute("SELECT cantidad FROM carrito WHERE orden_id = %s AND producto_id = %s", 
                         (orden_id, producto_id))
            resultado = cursor.fetchone()
            
            if resultado and resultado[0] > 1:
                # Disminuir cantidad
                cursor.execute("UPDATE carrito SET cantidad = cantidad - 1 WHERE orden_id = %s AND producto_id = %s",
                             (orden_id, producto_id))
            else:
                # Eliminar item
                cursor.execute("DELETE FROM carrito WHERE orden_id = %s AND producto_id = %s",
                             (orden_id, producto_id))
            
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error al quitar del carrito: {e}")
            return False

    def obtener_carrito_y_total(self, orden_id):
        sql = """
        SELECT p.nombre, c.cantidad, c.precio_unitario * c.cantidad AS subtotal
        FROM carrito c
        JOIN productos p ON c.producto_id = p.id
        WHERE c.orden_id = %s
        """
        self.cursor.execute(sql, (orden_id,))
        productos = self.cursor.fetchall()

        sql_total = "SELECT SUM(cantidad * precio_unitario) FROM carrito WHERE orden_id = %s"
        self.cursor.execute(sql_total, (orden_id,))
        total = self.cursor.fetchone()[0] or 0.0

        return productos, total

    def obtener_total(self, orden_id):
        sql = "SELECT SUM(cantidad * precio_unitario) FROM carrito WHERE orden_id = %s"
        self.cursor.execute(sql, (orden_id,))
        total = self.cursor.fetchone()[0]
        return total or 0.0

    # ---------------- PAGO ----------------

    def obtener_metodo_pago_id(self, tipo):
        sql = "SELECT id FROM metodo_pago WHERE tipo = %s"
        self.cursor.execute(sql, (tipo,))
        result = self.cursor.fetchone()
        if result:
            return result[0]
        else:
            self.cursor.execute(
                "INSERT INTO metodo_pago (tipo, descripcion) VALUES (%s, %s)",
                (tipo, f"Pago por {tipo}")
            )
            self.conn.commit()
            return self.cursor.lastrowid

    def insertar_pago(self, orden_id, metodo_pago_id, monto):
        sql = "INSERT INTO pago (orden_id, metodo_pago_id, monto) VALUES (%s, %s, %s)"
        self.cursor.execute(sql, (orden_id, metodo_pago_id, monto))
        self.conn.commit()

    def agregar_producto(self, nombre, precio, categoria):
        try:
            cursor = self.conn.cursor()
            query = "INSERT INTO productos (nombre, precio, categoria) VALUES (%s, %s, %s)"
            cursor.execute(query, (nombre, precio, categoria))
            self.conn.commit()
            cursor.close()
            print("¡Producto agregado!")
        except Exception as e:
            print(f"Error al agregar producto: {e}")