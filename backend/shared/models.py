from sqlalchemy import Column, String, DateTime, ForeignKey, Enum as SQLEnum, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime
import enum

from backend.shared.database import Base


class EstadoIndicador(str, enum.Enum):
    BORRADOR = "borrador"
    PENDIENTE_APROBACION = "pendiente_aprobacion"
    APROBADO = "aprobado"
    RECHAZADO = "rechazado"


class EstadoAprobacion(str, enum.Enum):
    PENDIENTE1 = "pendiente1"
    PENDIENTE2 = "pendiente2"
    APROBADO = "aprobado"
    RECHAZADO = "rechazado"


class TipoCambio(str, enum.Enum):
    CARGA = "carga"
    EDICION = "edicion"
    APROBACION = "aprobacion"


class EstadoAdvertencia(str, enum.Enum):
    ACTIVA = "activa"
    RESUELTA = "resuelta"


class BaseModel:
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Usuario(Base, BaseModel):
    __tablename__ = "usuario"

    nombre = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    rol_id = Column(UUID(as_uuid=True), ForeignKey("rol.id"), nullable=False)

    rol = relationship("Rol", back_populates="usuarios")
    historicos = relationship("HistoricoIndicador", back_populates="usuario_cambio")
    aprobaciones_solicitadas = relationship(
        "AprobacionIndicador",
        foreign_keys="AprobacionIndicador.usuario_id_solicitante",
        back_populates="solicitante"
    )
    aprobaciones_primera = relationship(
        "AprobacionIndicador",
        foreign_keys="AprobacionIndicador.usuario_id_aprobador1",
        back_populates="aprobador1"
    )
    aprobaciones_segunda = relationship(
        "AprobacionIndicador",
        foreign_keys="AprobacionIndicador.usuario_id_aprobador2",
        back_populates="aprobador2"
    )


class Rol(Base, BaseModel):
    __tablename__ = "rol"

    nombre = Column(String(100), nullable=False, unique=True)

    usuarios = relationship("Usuario", back_populates="rol")
    permisos = relationship("Permiso", secondary="rol_permiso", back_populates="roles")


class Permiso(Base, BaseModel):
    __tablename__ = "permiso"

    nombre = Column(String(100), nullable=False, unique=True)

    roles = relationship("Rol", secondary="rol_permiso", back_populates="permisos")


class RolPermiso(Base, BaseModel):
    __tablename__ = "rol_permiso"

    rol_id = Column(UUID(as_uuid=True), ForeignKey("rol.id"), primary_key=True)
    permiso_id = Column(UUID(as_uuid=True), ForeignKey("permiso.id"), primary_key=True)

    rol = relationship("Rol", back_populates="permisos")
    permiso = relationship("Permiso", back_populates="roles")


class Modulo(Base, BaseModel):
    __tablename__ = "modulo"

    nombre = Column(String(255), nullable=False)

    indicadores = relationship("Indicador", back_populates="modulo")


class Indicador(Base, BaseModel):
    __tablename__ = "indicador"

    nombre = Column(String(255), nullable=False)
    descripcion = Column(String(1000), nullable=True)
    modulo_id = Column(UUID(as_uuid=True), ForeignKey("modulo.id"), nullable=False)
    valor_actual = Column(String(100), nullable=True)
    fecha_ultima_actualizacion = Column(DateTime, nullable=True)
    estado = Column(SQLEnum(EstadoIndicador), default=EstadoIndicador.BORRADOR, nullable=False)
    fecha_publicacion = Column(DateTime, nullable=True)

    modulo = relationship("Modulo", back_populates="indicadores")
    historicos = relationship("HistoricoIndicador", back_populates="indicador")
    advertencias = relationship("AdvertenciaVigencia", back_populates="indicador")
    aprobacion = relationship("AprobacionIndicador", back_populates="indicador", uselist=False)


class HistoricoIndicador(Base, BaseModel):
    __tablename__ = "historico_indicador"

    indicador_id = Column(UUID(as_uuid=True), ForeignKey("indicador.id"), nullable=False)
    valor_anterior = Column(String(100), nullable=True)
    valor_nuevo = Column(String(100), nullable=True)
    fecha_cambio = Column(DateTime, default=datetime.utcnow, nullable=False)
    usuario_id_cambio = Column(UUID(as_uuid=True), ForeignKey("usuario.id"), nullable=False)
    tipo_cambio = Column(SQLEnum(TipoCambio), nullable=False)

    indicador = relationship("Indicador", back_populates="historicos")
    usuario_cambio = relationship("Usuario", back_populates="historicos")


class AprobacionIndicador(Base, BaseModel):
    __tablename__ = "aprobacion_indicador"

    indicador_id = Column(UUID(as_uuid=True), ForeignKey("indicador.id"), nullable=False)
    usuario_id_solicitante = Column(UUID(as_uuid=True), ForeignKey("usuario.id"), nullable=False)
    usuario_id_aprobador1 = Column(UUID(as_uuid=True), ForeignKey("usuario.id"), nullable=True)
    usuario_id_aprobador2 = Column(UUID(as_uuid=True), ForeignKey("usuario.id"), nullable=True)
    fecha_solicitud = Column(DateTime, default=datetime.utcnow, nullable=False)
    fecha_aprobacion1 = Column(DateTime, nullable=True)
    fecha_aprobacion2 = Column(DateTime, nullable=True)
    estado = Column(SQLEnum(EstadoAprobacion), default=EstadoAprobacion.PENDIENTE1, nullable=False)
    comentarios = Column(Text, nullable=True)

    indicador = relationship("Indicador", back_populates="aprobacion")
    solicitante = relationship("Usuario", foreign_keys=[usuario_id_solicitante], back_populates="aprobaciones_solicitadas")
    aprobador1 = relationship("Usuario", foreign_keys=[usuario_id_aprobador1], back_populates="aprobaciones_primera")
    aprobador2 = relationship("Usuario", foreign_keys=[usuario_id_aprobador2], back_populates="aprobaciones_segunda")


class AdvertenciaVigencia(Base, BaseModel):
    __tablename__ = "advertencia_vigencia"

    indicador_id = Column(UUID(as_uuid=True), ForeignKey("indicador.id"), nullable=False)
    fecha_advertencia = Column(DateTime, default=datetime.utcnow, nullable=False)
    estado = Column(SQLEnum(EstadoAdvertencia), default=EstadoAdvertencia.ACTIVA, nullable=False)

    indicador = relationship("Indicador", back_populates="advertencias")
