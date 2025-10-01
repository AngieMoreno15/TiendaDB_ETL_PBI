from extract import extract_clientes, extract_productos, extract_ventas
from transform import transform_clientes, transform_productos, transform_ventas
from load import load_clientes, load_productos, load_ventas
from config import get_connection, SQL_SERVERS

def main():
    try:
        # Conexión usando config.py (puedes cambiar a "destino" si quieres otra DB)
        conn = get_connection(tipo="origen")
        cursor = conn.cursor()
        print("Conexión exitosa a SQL Server ✅")

        # ETL de Clientes
        clientes = extract_clientes(cursor)
        clientes_tr = transform_clientes(clientes)
        load_clientes(clientes_tr, cursor)

        # ETL de Productos
        productos = extract_productos(cursor)
        productos_tr = transform_productos(productos)
        load_productos(productos_tr, cursor)

        # ETL de Ventas
        ventas = extract_ventas(cursor)
        ventas_tr = transform_ventas(ventas)
        load_ventas(ventas_tr, cursor)

        # Confirmar cambios
        conn.commit()
        print("ETL completado con éxito.")

    except Exception as e:
        print("Error en ETL:", e)

    finally:
        if 'conn' in locals():
            conn.close()
            print("Conexión cerrada.")

if __name__ == "__main__":
    main()