from fastapi import FastAPI
from .queries import (
    obtener_clientes,
    obtener_productos,
    obtener_ventas,
    ventas_totales_por_mes_categoria,
    top5_clientes_ultimo_anio,
    resumen_clientes
)

app = FastAPI()

@app.get("/")
def root():
    return {"mensaje": "API funcionando 🎉"}

@app.get("/clientes")
def get_clientes():
    return obtener_clientes()

@app.get("/productos")
def get_productos():
    return obtener_productos()

@app.get("/ventas")
def get_ventas():
    return obtener_ventas()

@app.get("/ventas_totales")
def get_ventas_totales():
    return ventas_totales_por_mes_categoria()

@app.get("/top5_clientes")
def get_top5_clientes():
    return top5_clientes_ultimo_anio()

@app.get("/resumen_clientes")
def get_resumen_clientes():
    return resumen_clientes()