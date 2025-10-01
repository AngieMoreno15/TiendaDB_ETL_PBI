USE TiendaDB;
GO

-- Resumen de ventas por categoría y mes
-- Muestra: categoría, año, nombre del mes y total de ventas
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