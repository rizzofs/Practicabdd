-- =====================================================
-- EJEMPLO: SISTEMA DE FACTURACIÓN - ENFOQUE RELACIONAL
-- =====================================================
-- Este archivo muestra la implementación tradicional SQL
-- con tablas separadas y relaciones mediante claves foráneas

-- Crear base de datos
CREATE DATABASE sistema_facturacion;
USE sistema_facturacion;

-- =====================================================
-- 1. TABLA DE CLIENTES
-- =====================================================
CREATE TABLE clientes (
    id_cliente INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE,
    telefono VARCHAR(20),
    fecha_registro DATE DEFAULT (CURRENT_DATE),
    activo BOOLEAN DEFAULT TRUE
);

-- =====================================================
-- 2. TABLA DE PRODUCTOS
-- =====================================================
CREATE TABLE productos (
    id_producto INT PRIMARY KEY AUTO_INCREMENT,
    codigo VARCHAR(50) UNIQUE NOT NULL,
    descripcion VARCHAR(200) NOT NULL,
    precio DECIMAL(10,2) NOT NULL,
    stock INT DEFAULT 0,
    categoria VARCHAR(100),
    activo BOOLEAN DEFAULT TRUE
);

-- =====================================================
-- 3. TABLA DE FACTURAS (CABECERA)
-- =====================================================
CREATE TABLE facturas (
    id_factura INT PRIMARY KEY AUTO_INCREMENT,
    numero_factura VARCHAR(20) UNIQUE NOT NULL,
    id_cliente INT NOT NULL,
    fecha_factura DATE NOT NULL,
    fecha_vencimiento DATE,
    subtotal DECIMAL(12,2) NOT NULL DEFAULT 0,
    impuesto DECIMAL(12,2) NOT NULL DEFAULT 0,
    total DECIMAL(12,2) NOT NULL DEFAULT 0,
    estado ENUM('PENDIENTE', 'PAGADA', 'VENCIDA', 'CANCELADA') DEFAULT 'PENDIENTE',
    observaciones TEXT,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_modificacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente) ON DELETE RESTRICT
);

-- =====================================================
-- 4. TABLA DE DETALLES DE FACTURA
-- =====================================================
CREATE TABLE detalle_factura (
    id_detalle INT PRIMARY KEY AUTO_INCREMENT,
    id_factura INT NOT NULL,
    id_producto INT NOT NULL,
    cantidad INT NOT NULL,
    precio_unitario DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(12,2) NOT NULL,
    descuento DECIMAL(10,2) DEFAULT 0,
    impuesto DECIMAL(10,2) DEFAULT 0,
    
    FOREIGN KEY (id_factura) REFERENCES facturas(id_factura) ON DELETE CASCADE,
    FOREIGN KEY (id_producto) REFERENCES productos(id_producto) ON DELETE RESTRICT
);

-- =====================================================
-- 5. TABLA DE PAGOS
-- =====================================================
CREATE TABLE pagos (
    id_pago INT PRIMARY KEY AUTO_INCREMENT,
    id_factura INT NOT NULL,
    monto DECIMAL(12,2) NOT NULL,
    fecha_pago DATE NOT NULL,
    metodo_pago ENUM('EFECTIVO', 'TARJETA', 'TRANSFERENCIA', 'CHEQUE') NOT NULL,
    numero_comprobante VARCHAR(100),
    observaciones TEXT,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (id_factura) REFERENCES facturas(id_factura) ON DELETE CASCADE
);

-- =====================================================
-- 6. TABLA DE DIRECCIONES DE CLIENTES
-- =====================================================
CREATE TABLE direcciones_cliente (
    id_direccion INT PRIMARY KEY AUTO_INCREMENT,
    id_cliente INT NOT NULL,
    tipo_direccion ENUM('FACTURACION', 'ENVIO', 'PRINCIPAL') DEFAULT 'PRINCIPAL',
    calle VARCHAR(200) NOT NULL,
    numero VARCHAR(20),
    ciudad VARCHAR(100) NOT NULL,
    codigo_postal VARCHAR(20),
    provincia VARCHAR(100),
    pais VARCHAR(100) DEFAULT 'Argentina',
    activa BOOLEAN DEFAULT TRUE,
    
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente) ON DELETE CASCADE
);

-- =====================================================
-- ÍNDICES PARA MEJORAR RENDIMIENTO
-- =====================================================
CREATE INDEX idx_facturas_cliente ON facturas(id_cliente);
CREATE INDEX idx_facturas_fecha ON facturas(fecha_factura);
CREATE INDEX idx_facturas_estado ON facturas(estado);
CREATE INDEX idx_detalle_factura ON detalle_factura(id_factura);
CREATE INDEX idx_detalle_producto ON detalle_factura(id_producto);
CREATE INDEX idx_pagos_factura ON pagos(id_factura);
CREATE INDEX idx_direcciones_cliente ON direcciones_cliente(id_cliente);

-- =====================================================
-- DATOS DE EJEMPLO
-- =====================================================

-- Insertar clientes
INSERT INTO clientes (nombre, apellido, email, telefono) VALUES
('Juan', 'Pérez', 'juan.perez@email.com', '11-1234-5678'),
('María', 'González', 'maria.gonzalez@email.com', '11-2345-6789'),
('Carlos', 'López', 'carlos.lopez@email.com', '11-3456-7890'),
('Ana', 'Martínez', 'ana.martinez@email.com', '11-4567-8901');

-- Insertar productos
INSERT INTO productos (codigo, descripcion, precio, stock, categoria) VALUES
('PROD001', 'Laptop Dell Inspiron 15', 850000.00, 10, 'Informática'),
('PROD002', 'Mouse Inalámbrico Logitech', 15000.00, 50, 'Informática'),
('PROD003', 'Teclado Mecánico RGB', 45000.00, 25, 'Informática'),
('PROD004', 'Monitor Samsung 24"', 180000.00, 15, 'Informática'),
('PROD005', 'Impresora HP LaserJet', 120000.00, 8, 'Informática');

-- Insertar direcciones
INSERT INTO direcciones_cliente (id_cliente, tipo_direccion, calle, numero, ciudad, codigo_postal, provincia) VALUES
(1, 'PRINCIPAL', 'Av. Corrientes', '1234', 'Buenos Aires', '1043', 'CABA'),
(2, 'PRINCIPAL', 'Calle Florida', '567', 'Buenos Aires', '1005', 'CABA'),
(3, 'PRINCIPAL', 'Av. Santa Fe', '890', 'Buenos Aires', '1060', 'CABA'),
(4, 'PRINCIPAL', 'Av. 9 de Julio', '1500', 'Buenos Aires', '1073', 'CABA');

-- Insertar facturas
INSERT INTO facturas (numero_factura, id_cliente, fecha_factura, fecha_vencimiento, subtotal, impuesto, total, estado) VALUES
('FAC-2024-001', 1, '2024-01-15', '2024-02-15', 850000.00, 178500.00, 1028500.00, 'PAGADA'),
('FAC-2024-002', 2, '2024-01-16', '2024-02-16', 195000.00, 40950.00, 235950.00, 'PENDIENTE'),
('FAC-2024-003', 3, '2024-01-17', '2024-02-17', 225000.00, 47250.00, 272250.00, 'PENDIENTE');

-- Insertar detalles de factura
INSERT INTO detalle_factura (id_factura, id_producto, cantidad, precio_unitario, subtotal, impuesto) VALUES
-- Factura 1
(1, 1, 1, 850000.00, 850000.00, 178500.00),
-- Factura 2
(2, 2, 2, 15000.00, 30000.00, 6300.00),
(2, 3, 1, 45000.00, 45000.00, 9450.00),
(2, 4, 1, 180000.00, 180000.00, 37800.00),
-- Factura 3
(3, 3, 2, 45000.00, 90000.00, 18900.00),
(3, 4, 1, 180000.00, 180000.00, 37800.00);

-- Insertar pagos
INSERT INTO pagos (id_factura, monto, fecha_pago, metodo_pago, numero_comprobante) VALUES
(1, 1028500.00, '2024-01-20', 'TRANSFERENCIA', 'TRF-2024-001');

-- =====================================================
-- CONSULTAS DE EJEMPLO
-- =====================================================

-- 1. Obtener factura completa con cliente y detalles
SELECT 
    f.numero_factura,
    f.fecha_factura,
    f.total,
    f.estado,
    c.nombre,
    c.apellido,
    c.email,
    COUNT(df.id_detalle) as cantidad_items,
    SUM(df.cantidad) as total_productos
FROM facturas f
JOIN clientes c ON f.id_cliente = c.id_cliente
LEFT JOIN detalle_factura df ON f.id_factura = df.id_factura
GROUP BY f.id_factura, f.numero_factura, f.fecha_factura, f.total, f.estado, c.nombre, c.apellido, c.email;

-- 2. Obtener detalles de una factura específica
SELECT 
    f.numero_factura,
    p.codigo,
    p.descripcion,
    df.cantidad,
    df.precio_unitario,
    df.subtotal
FROM facturas f
JOIN detalle_factura df ON f.id_factura = df.id_factura
JOIN productos p ON df.id_producto = p.id_producto
WHERE f.numero_factura = 'FAC-2024-001';

-- 3. Reporte de ventas por cliente
SELECT 
    c.nombre,
    c.apellido,
    COUNT(f.id_factura) as total_facturas,
    SUM(f.total) as total_ventas,
    AVG(f.total) as promedio_factura
FROM clientes c
LEFT JOIN facturas f ON c.id_cliente = f.id_cliente
GROUP BY c.id_cliente, c.nombre, c.apellido
ORDER BY total_ventas DESC;

-- 4. Productos más vendidos
SELECT 
    p.codigo,
    p.descripcion,
    SUM(df.cantidad) as total_vendido,
    SUM(df.subtotal) as total_ingresos
FROM productos p
JOIN detalle_factura df ON p.id_producto = df.id_producto
GROUP BY p.id_producto, p.codigo, p.descripcion
ORDER BY total_vendido DESC;

-- 5. Facturas pendientes de pago
SELECT 
    f.numero_factura,
    f.fecha_factura,
    f.fecha_vencimiento,
    f.total,
    c.nombre,
    c.apellido,
    DATEDIFF(CURRENT_DATE, f.fecha_vencimiento) as dias_vencido
FROM facturas f
JOIN clientes c ON f.id_cliente = c.id_cliente
WHERE f.estado = 'PENDIENTE'
ORDER BY f.fecha_vencimiento;

-- =====================================================
-- TRIGGERS DE EJEMPLO (Tipo A y B)
-- =====================================================

-- Trigger para actualizar totales de factura (Tipo B - atributo directo)
DELIMITER //
CREATE TRIGGER actualizar_totales_factura
AFTER INSERT ON detalle_factura
FOR EACH ROW
BEGIN
    UPDATE facturas 
    SET subtotal = (
        SELECT COALESCE(SUM(subtotal), 0) 
        FROM detalle_factura 
        WHERE id_factura = NEW.id_factura
    ),
    impuesto = (
        SELECT COALESCE(SUM(impuesto), 0) 
        FROM detalle_factura 
        WHERE id_factura = NEW.id_factura
    ),
    total = subtotal + impuesto
    WHERE id_factura = NEW.id_factura;
END//
DELIMITER ;

-- Trigger para actualizar stock de productos
DELIMITER //
CREATE TRIGGER actualizar_stock_producto
AFTER INSERT ON detalle_factura
FOR EACH ROW
BEGIN
    UPDATE productos 
    SET stock = stock - NEW.cantidad 
    WHERE id_producto = NEW.id_producto;
END//
DELIMITER ;

-- =====================================================
-- STORED PROCEDURES DE EJEMPLO
-- =====================================================

-- Procedimiento para crear una nueva factura completa
DELIMITER //
CREATE PROCEDURE CrearFacturaCompleta(
    IN p_numero_factura VARCHAR(20),
    IN p_id_cliente INT,
    IN p_fecha_vencimiento DATE,
    IN p_observaciones TEXT
)
BEGIN
    DECLARE v_id_factura INT;
    
    -- Insertar factura
    INSERT INTO facturas (numero_factura, id_cliente, fecha_factura, fecha_vencimiento, observaciones)
    VALUES (p_numero_factura, p_id_cliente, CURRENT_DATE, p_fecha_vencimiento, p_observaciones);
    
    -- Obtener ID de la factura creada
    SET v_id_factura = LAST_INSERT_ID();
    
    -- Retornar el ID de la factura
    SELECT v_id_factura as id_factura_creada;
END//
DELIMITER ;

-- Procedimiento para procesar pago
DELIMITER //
CREATE PROCEDURE ProcesarPago(
    IN p_id_factura INT,
    IN p_monto DECIMAL(12,2),
    IN p_metodo_pago VARCHAR(20),
    IN p_numero_comprobante VARCHAR(100)
)
BEGIN
    DECLARE v_total_factura DECIMAL(12,2);
    DECLARE v_total_pagado DECIMAL(12,2);
    
    -- Obtener total de la factura
    SELECT total INTO v_total_factura FROM facturas WHERE id_factura = p_id_factura;
    
    -- Obtener total ya pagado
    SELECT COALESCE(SUM(monto), 0) INTO v_total_pagado 
    FROM pagos WHERE id_factura = p_id_factura;
    
    -- Verificar si el pago no excede el total
    IF (v_total_pagado + p_monto) <= v_total_factura THEN
        -- Insertar pago
        INSERT INTO pagos (id_factura, monto, fecha_pago, metodo_pago, numero_comprobante)
        VALUES (p_id_factura, p_monto, CURRENT_DATE, p_metodo_pago, p_numero_comprobante);
        
        -- Actualizar estado de factura si está completamente pagada
        IF (v_total_pagado + p_monto) >= v_total_factura THEN
            UPDATE facturas SET estado = 'PAGADA' WHERE id_factura = p_id_factura;
        END IF;
        
        SELECT 'Pago procesado correctamente' as resultado;
    ELSE
        SELECT 'Error: El monto excede el total de la factura' as resultado;
    END IF;
END//
DELIMITER ;
