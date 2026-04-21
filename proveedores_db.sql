-- ═══════════════════════════════════════════════════
--  BASE DE DATOS: proveedores_db
--  Ejecutar en MySQL Workbench o línea de comandos
-- ═══════════════════════════════════════════════════

CREATE DATABASE IF NOT EXISTS proveedores_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE proveedores_db;

-- ─── Tabla principal ────────────────────────────────
CREATE TABLE IF NOT EXISTS proveedores (
    id_proveedor INT AUTO_INCREMENT PRIMARY KEY,
    nombre       VARCHAR(100)  NOT NULL,
    contacto     VARCHAR(100),
    telefono     VARCHAR(20),
    email        VARCHAR(100),
    direccion    VARCHAR(200),
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ─── Datos de ejemplo ───────────────────────────────
INSERT INTO proveedores (nombre, contacto, telefono, email, direccion) VALUES
('TechSupplies S.A.',    'Carlos Mora',    '2222-1111', 'carlos@techsupplies.com',   'San José, Escazú'),
('OfficeWorld CR',       'María Jiménez',  '2333-4444', 'maria@officeworld.cr',      'Heredia, Centro'),
('Distribuidora Norte',  'Luis Salas',     '2555-6666', 'luis@distrinorte.com',      'Alajuela, La Guácima'),
('ImportExport Global',  'Ana Vargas',     '2777-8888', 'ana@importexport.com',      'Cartago, Tres Ríos'),
('Logística Pacífico',   'Pedro Rojas',    '2999-0000', 'pedro@logipacif.com',       'Puntarenas, Centro');
