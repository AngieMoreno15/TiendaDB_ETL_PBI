from config import get_connection

def ventas_totales_por_mes_categoria():
    """
    Devuelve las ventas totales agrupadas por mes y categoría de producto.
    """
    conn = get_connection("origen")
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT 
            p.categoria,
            YEAR(v.fecha_venta) AS año,
            DATENAME(MONTH, v.fecha_venta) AS mes,
            SUM(v.cantidad * p.precio) AS total_ventas
        FROM Ventas v
        JOIN Productos p ON v.id_producto = p.id_producto
        GROUP BY
            p.categoria,
            YEAR(v.fecha_venta),
            MONTH(v.fecha_venta),
            DATENAME(MONTH, v.fecha_venta)
        ORDER BY
            año, MONTH(v.fecha_venta), p.categoria;
    """)
    
    rows = cursor.fetchall()
    columnas = [col[0] for col in cursor.description]
    conn.close()
    
    # Convertimos cada fila en un diccionario
    return [dict(zip(columnas, row)) for row in rows]

def top5_clientes_ultimo_anio():
    """
    Devuelve el TOP 5 de clientes con mayor total de compras en el último año registrado.
    """
    conn = get_connection("origen")
    cursor = conn.cursor()
    
    # Obtenemos el último año de ventas
    cursor.execute("SELECT MAX(YEAR(fecha_venta)) FROM Ventas")
    ultimo_anio = cursor.fetchone()[0]
    
    # Obtenemos el TOP 5 de clientes
    cursor.execute("""
        SELECT TOP 5
            c.nombre AS cliente,
            SUM(v.cantidad * p.precio) AS total_compras
        FROM Ventas v
        JOIN Clientes c ON v.id_cliente = c.id_cliente
        JOIN Productos p ON v.id_producto = p.id_producto
        WHERE YEAR(v.fecha_venta) = ?
        GROUP BY c.nombre
        ORDER BY total_compras DESC
    """, (ultimo_anio,))
    
    rows = cursor.fetchall()
    columnas = [col[0] for col in cursor.description]
    conn.close()
    
    return [dict(zip(columnas, row)) for row in rows]

def resumen_clientes():
    """
    Devuelve el resumen de clientes desde la vista vw_resumen_clientes
    """
    conn = get_connection("origen")
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM vw_resumen_clientes")
    
    rows = cursor.fetchall()
    columnas = [col[0] for col in cursor.description]
    conn.close()
    
    return [dict(zip(columnas, row)) for row in rows]

def obtener_clientes():
    conn = get_connection("origen")
    cursor = conn.cursor()
    
    cursor.execute("SELECT id_cliente, nombre, ciudad, fecha_registro FROM Clientes")
    
    rows = cursor.fetchall()
    columnas = [col[0] for col in cursor.description]
    conn.close()
    
    return [dict(zip(columnas, row)) for row in rows]

def obtener_productos():
    conn = get_connection("origen")
    cursor = conn.cursor()
    
    cursor.execute("SELECT id_producto, categoria, precio FROM Productos")
    
    rows = cursor.fetchall()
    columnas = [col[0] for col in cursor.description]
    conn.close()
    
    return [dict(zip(columnas, row)) for row in rows]

def obtener_ventas():
    conn = get_connection("origen")
    cursor = conn.cursor()
    
    cursor.execute("SELECT id_venta, id_cliente, id_producto, fecha_venta, cantidad FROM Ventas")
    
    rows = cursor.fetchall()
    columnas = [col[0] for col in cursor.description]
    conn.close()
    
    return [dict(zip(columnas, row)) for row in rows]