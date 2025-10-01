import pyodbc

# ===============================================
# Configuración de conexiones para ETL
# ===============================================

SQL_SERVERS = {
    "origen": {
        "driver": "ODBC Driver 18 for SQL Server",
        "server": "ANGIE15",       # Cambia si es otra instancia
        "database": "TiendaDB"
    },
    "destino": {
        "driver": "ODBC Driver 18 for SQL Server",
        "server": "ANGIE15",
        "database": "TiendaDB"
    }
}

def get_connection(tipo="origen"):
    """Devuelve conexión a SQL Server usando Windows Authentication.
    
    tipo: 'origen' o 'destino'
    """
    cfg = SQL_SERVERS[tipo]
    conn = pyodbc.connect(
        f"DRIVER={{{cfg['driver']}}};"
        f"SERVER={cfg['server']};"
        f"DATABASE={cfg['database']};"
        "Trusted_Connection=yes;"
        "Encrypt=no;" 
        "TrustServerCertificate=yes;"
    )
    return conn