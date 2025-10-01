def transform_clientes(data):
    return [(row['nombre'].upper(), row['ciudad'].upper(), row['fecha_registro']) for row in data]

def transform_productos(data):
    return [(row['categoria'].upper(), row['precio']) for row in data]

def transform_ventas(data):
    return [(row['id_cliente'], row['id_producto'], row['fecha_venta'], row['cantidad']) for row in data]