USE TiendaDB;
GO

-- Consultar todos los clientes con sus datos principales
SELECT id_cliente, nombre, ciudad, fecha_registro FROM Clientes;

-- Consultar todos los productos con su categoría y precio
SELECT id_producto, categoria, precio FROM Productos;

-- Consultar todas las ventas con detalles de cliente, producto, fecha y cantidad
SELECT id_venta, id_cliente, id_producto, fecha_venta, cantidad FROM Ventas;

-- Consultar resumen de clientes con total de compras y fecha de última compra
-- Ordenado de mayor a menor según total_compras
SELECT cliente, ciudad, total_compras, ultima_compra FROM vw_resumen_clientes ORDER BY total_compras DESC;