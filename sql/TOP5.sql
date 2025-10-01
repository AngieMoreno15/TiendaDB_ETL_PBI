USE TiendaDB;
GO

-- ============================================
-- Consulta: TOP 5 clientes con mayores compras en el último año registrado
-- Descripción:
--   Detecta automáticamente el último año de ventas
--   Calcula el total de compras por cliente en ese año
--   Devuelve los 5 clientes que más compraron
-- ============================================

-- Variable para almacenar el último año con ventas
DECLARE @ultimo_anio INT;

-- Obtener el último año de ventas registrado en la tabla Ventas
SELECT @ultimo_anio = MAX(YEAR(fecha_venta)) FROM Ventas;

-- Obtener el TOP 5 de clientes con mayor total de compras en ese año
SELECT TOP 5
    c.nombre AS cliente,
    SUM(v.cantidad * p.precio) AS total_compras
FROM Ventas v
JOIN Clientes c ON v.id_cliente = c.id_cliente
JOIN Productos p ON v.id_producto = p.id_producto
WHERE YEAR(v.fecha_venta) = @ultimo_anio
GROUP BY c.nombre
ORDER BY total_compras DESC;