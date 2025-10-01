USE TiendaDB;
GO
-- ============================================
-- Vista: vw_resumen_clientes
-- Descripción: Resumen de compras por cliente.
-- Columnas:
--   cliente       = Nombre del cliente
--   ciudad        = Ciudad de residencia
--   total_compras = Suma de todas las compras realizadas
--   ultima_compra = Fecha de la última compra registrada
-- ============================================

CREATE VIEW vw_resumen_clientes AS
SELECT
    c.nombre AS cliente,
    c.ciudad,
    SUM(v.cantidad * p.precio) AS total_compras,
    MAX(v.fecha_venta) AS ultima_compra
FROM Clientes c
LEFT JOIN Ventas v ON c.id_cliente = v.id_cliente
LEFT JOIN Productos p ON v.id_producto = p.id_producto
GROUP BY c.nombre, c.ciudad;