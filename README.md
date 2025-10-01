
# 📊 ETL_Tienda

Proyecto ETL para gestión de clientes, productos y ventas en SQL Server.

Incluye:
   * Extract → Transform → Load en Python (extract.py, transform.py, load.py).
   * Scripts SQL para crear la base de datos y tablas (sql/create.sql).
   * API con consultas SQL listas para usar (api/queries.py).
   * Integración con Power BI para análisis de ventas:
      - Ventas por categoría
      - Ventas por mes y categoría
      - Cliente que más compra

---

## ⚙️ Requisitos
   * Python 3.10+
   * Virtualenv (opcional)
   * SQL Server con la base de datos TiendaDB
   * Power BI Desktop

---

## 🛠️ Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/tu-usuario/ETL_Tienda.git
cd ETL_Tienda
```

2. Crear entorno virtual e instalar dependencias:
```bash
python -m venv venv
# Linux/Mac
source venv/bin/activate
# Windows
venv\Scripts\activate
pip install -r requirements.txt
```

3. Configurar conexión SQL en config.py:
```python
SQL_SERVER = "ANGIE15"       # tu servidor
DATABASE = "TiendaDB"
USER = "tu_usuario"          # si usas SQL Auth
PASSWORD = "tu_contraseña"   # si usas SQL Auth
```

---

## 🔧 Uso
Ejecutar ETL completo
```bash
python main.py
```

Esto ejecuta:
   1. extract.py → extrae los datos de la fuente.
   2. transform.py → limpia y prepara los datos.
   3. load.py → carga los datos a SQL Server (Clientes, Productos, Ventas).

---

## 📈 Conectar Power BI

1. Abrir Power BI Desktop.

2. Conectar a SQL Server:
   * Servidor: ANGIE15
   * Base de datos: TiendaDB
   * Método de autenticación: Windows / SQL Server según tu configuración.

3. Abrir el archivo Power BI desde el repositorio:
   * [Abrir dashboard Power BI](dashboards/ApiTienda.pbix)

4. Visualizaciones incluidas:
   * Ventas por categoría
   * Categorías por mes
   * Cliente que más compra

---

## 🗂 Estructura del proyecto
```graphql
ETL_Tienda/
│
├─ config.py           # Configuración de conexión SQL
├─ extract.py          # Extracción de datos
├─ transform.py        # Transformación de datos
├─ load.py             # Carga de datos a SQL Server
├─ main.py             # Orquestador ETL
│
├─ sql/
│  ├─ create.sql       # Crear base de datos y tablas
│  ├─ create_data.sql  # Insertar datos de prueba
│  ├─ create_view.sql  # Crear vistas
│  ├─ select.sql       # Consultas para ver datos
│  ├─ top5.sql         # Top 5 de clientes
│  └─ ventas_totales.sql # Ventas totales
│
├── dashboards/        # Archivos de Power BI
│ └── ApiTienda.pbix
│
└─ api/
   ├─ __init__.py
   ├─ queries.py       # Consultas SQL predefinidas
   └─ main.py          # API para exponer datos
```

---

## 🤝 Contribuciones

1.Haz un fork del repositorio.

2.Crear una rama nueva:
```bash
git checkout -b feature/nueva-funcionalidad
```
3.Hacer pull request.