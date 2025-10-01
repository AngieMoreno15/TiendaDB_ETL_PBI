def load_clientes(data, cursor):
    for nombre, ciudad, fecha in data:
        cursor.execute(
            "INSERT INTO Clientes (nombre, ciudad, fecha_registro) VALUES (?, ?, ?)",
            (nombre, ciudad, fecha)
        )

def load_productos(data, cursor):
    for categoria, precio in data:
        cursor.execute(
            "INSERT INTO Productos (categoria, precio) VALUES (?, ?)",
            (categoria, precio)
        )

def load_ventas(data, cursor):
    for id_cliente, id_producto, fecha, cantidad in data:
        cursor.execute(
            "INSERT INTO Ventas (id_cliente, id_producto, fecha_venta, cantidad) VALUES (?, ?, ?, ?)",
            (id_cliente, id_producto, fecha, cantidad)
        )