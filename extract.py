def extract_clientes(cursor):
    cursor.execute("SELECT id_cliente, nombre, ciudad, fecha_registro FROM Clientes")
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]

def extract_productos(cursor):
    cursor.execute("SELECT id_producto, categoria, precio FROM Productos")
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]

def extract_ventas(cursor):
    cursor.execute("SELECT id_venta, id_cliente, id_producto, fecha_venta, cantidad FROM Ventas")
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]