-- Portal de Indicadores Metropolitanos - Schema SQL
-- PostgreSQL 15

-- Extension for UUID generation
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Enum types
CREATE TYPE estado_indicador AS ENUM ('borrador', 'pendiente_aprobacion', 'aprobado', 'rechazado');
CREATE TYPE estado_aprobacion AS ENUM ('pendiente1', 'pendiente2', 'aprobado', 'rechazado');
CREATE TYPE tipo_cambio AS ENUM ('carga', 'edicion', 'aprobacion');
CREATE TYPE estado_advertencia AS ENUM ('activa', 'resuelta');

-- Table: rol
CREATE TABLE rol (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    nombre VARCHAR(100) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_rol_nombre ON rol(nombre);

-- Table: permiso
CREATE TABLE permiso (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    nombre VARCHAR(100) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_permiso_nombre ON permiso(nombre);

-- Table: rol_permiso (Many-to-Many)
CREATE TABLE rol_permiso (
    rol_id UUID NOT NULL REFERENCES rol(id) ON DELETE CASCADE,
    permiso_id UUID NOT NULL REFERENCES permiso(id) ON DELETE CASCADE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (rol_id, permiso_id)
);

CREATE INDEX idx_rol_permiso_rol_id ON rol_permiso(rol_id);
CREATE INDEX idx_rol_permiso_permiso_id ON rol_permiso(permiso_id);

-- Table: usuario
CREATE TABLE usuario (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    nombre VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    rol_id UUID NOT NULL REFERENCES rol(id) ON DELETE RESTRICT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_usuario_email ON usuario(email);
CREATE INDEX idx_usuario_rol_id ON usuario(rol_id);

-- Table: modulo
CREATE TABLE modulo (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    nombre VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_modulo_nombre ON modulo(nombre);

-- Table: indicador
CREATE TABLE indicador (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    nombre VARCHAR(255) NOT NULL,
    descripcion VARCHAR(1000),
    modulo_id UUID NOT NULL REFERENCES modulo(id) ON DELETE RESTRICT,
    valor_actual VARCHAR(100),
    fecha_ultima_actualizacion TIMESTAMP,
    estado estado_indicador DEFAULT 'borrador' NOT NULL,
    fecha_publicacion TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_indicador_modulo_id ON indicador(modulo_id);
CREATE INDEX idx_indicador_estado ON indicador(estado);
CREATE INDEX idx_indicador_fecha_ultima_actualizacion ON indicador(fecha_ultima_actualizacion);

-- Table: historico_indicador
CREATE TABLE historico_indicador (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    indicador_id UUID NOT NULL REFERENCES indicador(id) ON DELETE CASCADE,
    valor_anterior VARCHAR(100),
    valor_nuevo VARCHAR(100),
    fecha_cambio TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL,
    usuario_id_cambio UUID NOT NULL REFERENCES usuario(id) ON DELETE RESTRICT,
    tipo_cambio tipo_cambio NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_historico_indicador_indicador_id ON historico_indicador(indicador_id);
CREATE INDEX idx_historico_indicador_usuario_id_cambio ON historico_indicador(usuario_id_cambio);
CREATE INDEX idx_historico_indicador_fecha_cambio ON historico_indicador(fecha_cambio);

-- Table: aprobacion_indicador
CREATE TABLE aprobacion_indicador (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    indicador_id UUID NOT NULL REFERENCES indicador(id) ON DELETE CASCADE,
    usuario_id_solicitante UUID NOT NULL REFERENCES usuario(id) ON DELETE RESTRICT,
    usuario_id_aprobador1 UUID REFERENCES usuario(id) ON DELETE SET NULL,
    usuario_id_aprobador2 UUID REFERENCES usuario(id) ON DELETE SET NULL,
    fecha_solicitud TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL,
    fecha_aprobacion1 TIMESTAMP,
    fecha_aprobacion2 TIMESTAMP,
    estado estado_aprobacion DEFAULT 'pendiente1' NOT NULL,
    comentarios TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_aprobacion_indicador_indicador_id ON aprobacion_indicador(indicador_id);
CREATE INDEX idx_aprobacion_indicador_usuario_id_solicitante ON aprobacion_indicador(usuario_id_solicitante);
CREATE INDEX idx_aprobacion_indicador_usuario_id_aprobador1 ON aprobacion_indicador(usuario_id_aprobador1);
CREATE INDEX idx_aprobacion_indicador_usuario_id_aprobador2 ON aprobacion_indicador(usuario_id_aprobador2);
CREATE INDEX idx_aprobacion_indicador_estado ON aprobacion_indicador(estado);

-- Table: advertencia_vigencia
CREATE TABLE advertencia_vigencia (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    indicador_id UUID NOT NULL REFERENCES indicador(id) ON DELETE CASCADE,
    fecha_advertencia TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL,
    estado estado_advertencia DEFAULT 'activa' NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_advertencia_vigencia_indicador_id ON advertencia_vigencia(indicador_id);
CREATE INDEX idx_advertencia_vigencia_estado ON advertencia_vigencia(estado);

-- Seed data: Roles
INSERT INTO rol (id, nombre) VALUES
    ('a1b2c3d4-e5f6-7890-abcd-ef1234567890', 'Funcionario'),
    ('b2c3d4e5-f6a7-8901-bcde-f12345678901', 'Aprobador'),
    ('c3d4e5f6-a7b8-9012-cdef-123456789012', 'Admin'),
    ('d4e5f6a7-b8c9-0123-def0-234567890123', 'Comunicaciones');

-- Seed data: Permisos
INSERT INTO permiso (id, nombre) VALUES
    ('11111111-1111-1111-1111-111111111111', 'cargar_indicador'),
    ('22222222-2222-2222-2222-222222222222', 'aprobar_indicador'),
    ('33333333-3333-3333-3333-333333333333', 'gestionar_usuarios'),
    ('44444444-4444-4444-4444-444444444444', 'ver_auditoria'),
    ('55555555-5555-5555-5555-555555555555', 'exportar_pdf');

-- Seed data: Rol_Permiso mappings
-- Funcionario: cargar_indicador, ver_auditoria
INSERT INTO rol_permiso (rol_id, permiso_id) VALUES
    ('a1b2c3d4-e5f6-7890-abcd-ef1234567890', '11111111-1111-1111-1111-111111111111'),
    ('a1b2c3d4-e5f6-7890-abcd-ef1234567890', '44444444-4444-4444-4444-444444444444');

-- Aprobador: cargar_indicador, aprobar_indicador, ver_auditoria
INSERT INTO rol_permiso (rol_id, permiso_id) VALUES
    ('b2c3d4e5-f6a7-8901-bcde-f12345678901', '11111111-1111-1111-1111-111111111111'),
    ('b2c3d4e5-f6a7-8901-bcde-f12345678901', '22222222-2222-2222-2222-222222222222'),
    ('b2c3d4e5-f6a7-8901-bcde-f12345678901', '44444444-4444-4444-4444-444444444444');

-- Admin: all permisos
INSERT INTO rol_permiso (rol_id, permiso_id) VALUES
    ('c3d4e5f6-a7b8-9012-cdef-123456789012', '11111111-1111-1111-1111-111111111111'),
    ('c3d4e5f6-a7b8-9012-cdef-123456789012', '22222222-2222-2222-2222-222222222222'),
    ('c3d4e5f6-a7b8-9012-cdef-123456789012', '33333333-3333-3333-3333-333333333333'),
    ('c3d4e5f6-a7b8-9012-cdef-123456789012', '44444444-4444-4444-4444-444444444444'),
    ('c3d4e5f6-a7b8-9012-cdef-123456789012', '55555555-5555-5555-5555-555555555555');

-- Comunicaciones: cargar_indicador, ver_auditoria, exportar_pdf
INSERT INTO rol_permiso (rol_id, permiso_id) VALUES
    ('d4e5f6a7-b8c9-0123-def0-234567890123', '11111111-1111-1111-1111-111111111111'),
    ('d4e5f6a7-b8c9-0123-def0-234567890123', '44444444-4444-4444-4444-444444444444'),
    ('d4e5f6a7-b8c9-0123-def0-234567890123', '55555555-5555-5555-5555-555555555555');

-- Seed data: Modulos (5 módulos del observatorio)
INSERT INTO modulo (id, nombre) VALUES
    ('00000001-0001-0001-0001-000000000001', 'Seguridad Ciudadana'),
    ('00000002-0002-0002-0002-000000000002', 'Movilidad'),
    ('00000003-0003-0003-0003-000000000003', 'Medioambiente'),
    ('00000004-0004-0004-0004-000000000004', 'Inversión Pública'),
    ('00000005-0005-0005-0005-000000000005', 'Atención Ciudadana');
