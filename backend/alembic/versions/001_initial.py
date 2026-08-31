"""Initial migration - create all tables

Revision ID: 001
Revises:
Create Date: 2026-08-31

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = '001'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute('CREATE EXTENSION IF NOT EXISTS "uuid-ossp"')

    op.execute("""
        CREATE TYPE estado_indicador AS ENUM ('borrador', 'pendiente_aprobacion', 'aprobado', 'rechazado')
    """)
    op.execute("""
        CREATE TYPE estado_aprobacion AS ENUM ('pendiente1', 'pendiente2', 'aprobado', 'rechazado')
    """)
    op.execute("""
        CREATE TYPE tipo_cambio AS ENUM ('carga', 'edicion', 'aprobacion')
    """)
    op.execute("""
        CREATE TYPE estado_advertencia AS ENUM ('activa', 'resuelta')
    """)

    op.create_table(
        'rol',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('nombre', sa.String(100), nullable=False, unique=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
    )
    op.create_index('idx_rol_nombre', 'rol', ['nombre'])

    op.create_table(
        'permiso',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('nombre', sa.String(100), nullable=False, unique=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
    )
    op.create_index('idx_permiso_nombre', 'permiso', ['nombre'])

    op.create_table(
        'rol_permiso',
        sa.Column('rol_id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('permiso_id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['rol_id'], ['rol.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['permiso_id'], ['permiso.id'], ondelete='CASCADE'),
    )
    op.create_index('idx_rol_permiso_rol_id', 'rol_permiso', ['rol_id'])
    op.create_index('idx_rol_permiso_permiso_id', 'rol_permiso', ['permiso_id'])

    op.create_table(
        'usuario',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('nombre', sa.String(255), nullable=False),
        sa.Column('email', sa.String(255), nullable=False, unique=True),
        sa.Column('password_hash', sa.String(255), nullable=False),
        sa.Column('rol_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['rol_id'], ['rol.id'], ondelete='RESTRICT'),
    )
    op.create_index('idx_usuario_email', 'usuario', ['email'])
    op.create_index('idx_usuario_rol_id', 'usuario', ['rol_id'])

    op.create_table(
        'modulo',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('nombre', sa.String(255), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
    )
    op.create_index('idx_modulo_nombre', 'modulo', ['nombre'])

    op.create_table(
        'indicador',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('nombre', sa.String(255), nullable=False),
        sa.Column('descripcion', sa.String(1000), nullable=True),
        sa.Column('modulo_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('valor_actual', sa.String(100), nullable=True),
        sa.Column('fecha_ultima_actualizacion', sa.DateTime(), nullable=True),
        sa.Column('estado', postgresql.ENUM('borrador', 'pendiente_aprobacion', 'aprobado', 'rechazado', name='estado_indicador', create_type=False), nullable=False),
        sa.Column('fecha_publicacion', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['modulo_id'], ['modulo.id'], ondelete='RESTRICT'),
    )
    op.create_index('idx_indicador_modulo_id', 'indicador', ['modulo_id'])
    op.create_index('idx_indicador_estado', 'indicador', ['estado'])
    op.create_index('idx_indicador_fecha_ultima_actualizacion', 'indicador', ['fecha_ultima_actualizacion'])

    op.create_table(
        'historico_indicador',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('indicador_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('valor_anterior', sa.String(100), nullable=True),
        sa.Column('valor_nuevo', sa.String(100), nullable=True),
        sa.Column('fecha_cambio', sa.DateTime(), nullable=False),
        sa.Column('usuario_id_cambio', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('tipo_cambio', postgresql.ENUM('carga', 'edicion', 'aprobacion', name='tipo_cambio', create_type=False), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['indicador_id'], ['indicador.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['usuario_id_cambio'], ['usuario.id'], ondelete='RESTRICT'),
    )
    op.create_index('idx_historico_indicador_indicador_id', 'historico_indicador', ['indicador_id'])
    op.create_index('idx_historico_indicador_usuario_id_cambio', 'historico_indicador', ['usuario_id_cambio'])
    op.create_index('idx_historico_indicador_fecha_cambio', 'historico_indicador', ['fecha_cambio'])

    op.create_table(
        'aprobacion_indicador',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('indicador_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('usuario_id_solicitante', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('usuario_id_aprobador1', postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('usuario_id_aprobador2', postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('fecha_solicitud', sa.DateTime(), nullable=False),
        sa.Column('fecha_aprobacion1', sa.DateTime(), nullable=True),
        sa.Column('fecha_aprobacion2', sa.DateTime(), nullable=True),
        sa.Column('estado', postgresql.ENUM('pendiente1', 'pendiente2', 'aprobado', 'rechazado', name='estado_aprobacion', create_type=False), nullable=False),
        sa.Column('comentarios', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['indicador_id'], ['indicador.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['usuario_id_solicitante'], ['usuario.id'], ondelete='RESTRICT'),
        sa.ForeignKeyConstraint(['usuario_id_aprobador1'], ['usuario.id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['usuario_id_aprobador2'], ['usuario.id'], ondelete='SET NULL'),
    )
    op.create_index('idx_aprobacion_indicador_indicador_id', 'aprobacion_indicador', ['indicador_id'])
    op.create_index('idx_aprobacion_indicador_usuario_id_solicitante', 'aprobacion_indicador', ['usuario_id_solicitante'])
    op.create_index('idx_aprobacion_indicador_usuario_id_aprobador1', 'aprobacion_indicador', ['usuario_id_aprobador1'])
    op.create_index('idx_aprobacion_indicador_usuario_id_aprobador2', 'aprobacion_indicador', ['usuario_id_aprobador2'])
    op.create_index('idx_aprobacion_indicador_estado', 'aprobacion_indicador', ['estado'])

    op.create_table(
        'advertencia_vigencia',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('indicador_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('fecha_advertencia', sa.DateTime(), nullable=False),
        sa.Column('estado', postgresql.ENUM('activa', 'resuelta', name='estado_advertencia', create_type=False), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['indicador_id'], ['indicador.id'], ondelete='CASCADE'),
    )
    op.create_index('idx_advertencia_vigencia_indicador_id', 'advertencia_vigencia', ['indicador_id'])
    op.create_index('idx_advertencia_vigencia_estado', 'advertencia_vigencia', ['estado'])

    op.execute("""
        INSERT INTO rol (id, nombre, created_at, updated_at) VALUES
            ('a1b2c3d4-e5f6-7890-abcd-ef1234567890', 'Funcionario', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('b2c3d4e5-f6a7-8901-bcde-f12345678901', 'Aprobador', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('c3d4e5f6-a7b8-9012-cdef-123456789012', 'Admin', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('d4e5f6a7-b8c9-0123-def0-234567890123', 'Comunicaciones', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
    """)
    op.execute("""
        INSERT INTO permiso (id, nombre, created_at, updated_at) VALUES
            ('11111111-1111-1111-1111-111111111111', 'cargar_indicador', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('22222222-2222-2222-2222-222222222222', 'aprobar_indicador', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('33333333-3333-3333-3333-333333333333', 'gestionar_usuarios', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('44444444-4444-4444-4444-444444444444', 'ver_auditoria', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('55555555-5555-5555-5555-555555555555', 'exportar_pdf', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
    """)
    op.execute("""
        INSERT INTO rol_permiso (rol_id, permiso_id, created_at, updated_at) VALUES
            ('a1b2c3d4-e5f6-7890-abcd-ef1234567890', '11111111-1111-1111-1111-111111111111', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('a1b2c3d4-e5f6-7890-abcd-ef1234567890', '44444444-4444-4444-4444-444444444444', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('b2c3d4e5-f6a7-8901-bcde-f12345678901', '11111111-1111-1111-1111-111111111111', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('b2c3d4e5-f6a7-8901-bcde-f12345678901', '22222222-2222-2222-2222-222222222222', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('b2c3d4e5-f6a7-8901-bcde-f12345678901', '44444444-4444-4444-4444-444444444444', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('c3d4e5f6-a7b8-9012-cdef-123456789012', '11111111-1111-1111-1111-111111111111', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('c3d4e5f6-a7b8-9012-cdef-123456789012', '22222222-2222-2222-2222-222222222222', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('c3d4e5f6-a7b8-9012-cdef-123456789012', '33333333-3333-3333-3333-333333333333', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('c3d4e5f6-a7b8-9012-cdef-123456789012', '44444444-4444-4444-4444-444444444444', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('c3d4e5f6-a7b8-9012-cdef-123456789012', '55555555-5555-5555-5555-555555555555', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('d4e5f6a7-b8c9-0123-def0-234567890123', '11111111-1111-1111-1111-111111111111', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('d4e5f6a7-b8c9-0123-def0-234567890123', '44444444-4444-4444-4444-444444444444', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('d4e5f6a7-b8c9-0123-def0-234567890123', '55555555-5555-5555-5555-555555555555', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
    """)
    op.execute("""
        INSERT INTO modulo (id, nombre, created_at, updated_at) VALUES
            ('00000001-0001-0001-0001-000000000001', 'Seguridad Ciudadana', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('00000002-0002-0002-0002-000000000002', 'Movilidad', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('00000003-0003-0003-0003-000000000003', 'Medioambiente', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('00000004-0004-0004-0004-000000000004', 'Inversión Pública', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
            ('00000005-0005-0005-0005-000000000005', 'Atención Ciudadana', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
    """)


def downgrade() -> None:
    op.drop_table('advertencia_vigencia')
    op.drop_table('aprobacion_indicador')
    op.drop_table('historico_indicador')
    op.drop_table('indicador')
    op.drop_table('modulo')
    op.drop_table('usuario')
    op.drop_table('rol_permiso')
    op.drop_table('permiso')
    op.drop_table('rol')

    op.execute('DROP TYPE IF EXISTS estado_advertencia')
    op.execute('DROP TYPE IF EXISTS tipo_cambio')
    op.execute('DROP TYPE IF EXISTS estado_aprobacion')
    op.execute('DROP TYPE IF EXISTS estado_indicador')
