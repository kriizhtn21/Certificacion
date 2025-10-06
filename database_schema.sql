-- Crear base de datos
CREATE DATABASE IF NOT EXISTS tutoriza;
USE tutoriza;

-- Tabla de usuarios
CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Tabla de asesorías
CREATE TABLE IF NOT EXISTS asesorias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    tutor_id INT,
    materia VARCHAR(50) NOT NULL,
    descripcion VARCHAR(50) NOT NULL,
    fecha_solicitud DATE NOT NULL,
    hora_solicitud INT NOT NULL,
    estado ENUM('pendiente', 'confirmada', 'cancelada', 'completada') DEFAULT 'pendiente',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE,
    FOREIGN KEY (tutor_id) REFERENCES usuarios(id) ON DELETE SET NULL
);

-- Insertar algunos datos de ejemplo (opcional)
INSERT INTO usuarios (nombre, apellido, email, password) VALUES 
('Juan', 'Pérez', 'juan@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj8vKz8vKz8v'),
('María', 'González', 'maria@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj8vKz8vKz8v');

INSERT INTO asesorias (usuario_id, tutor_id, materia, descripcion, fecha_solicitud, hora_solicitud, estado) VALUES 
(1, 2, 'Matemáticas', 'Necesito ayuda con cálculo diferencial', '2025-01-15', 2, 'pendiente'),
(2, 1, 'Física', 'Repaso de mecánica cuántica para examen', '2025-01-16', 3, 'confirmada');
