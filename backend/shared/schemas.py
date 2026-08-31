from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime
from uuid import UUID
from enum import Enum


class EstadoIndicador(str, Enum):
    BORRADOR = "borrador"
    PENDIENTE_APROBACION = "pendiente_aprobacion"
    APROBADO = "aprobado"
    RECHAZADO = "rechazado"


class EstadoAprobacion(str, Enum):
    PENDIENTE1 = "pendiente1"
    PENDIENTE2 = "pendiente2"
    APROBADO = "aprobado"
    RECHAZADO = "rechazado"


class TipoCambio(str, Enum):
    CARGA = "carga"
    EDICION = "edicion"
    APROBACION = "aprobacion"


class EstadoAdvertencia(str, Enum):
    ACTIVA = "activa"
    RESUELTA = "resuelta"


class RolBase(BaseModel):
    nombre: str


class RolCreate(RolBase):
    pass


class RolResponse(RolBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class PermisoBase(BaseModel):
    nombre: str


class PermisoCreate(PermisoBase):
    pass


class PermisoResponse(PermisoBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class UsuarioBase(BaseModel):
    nombre: str
    email: EmailStr


class UsuarioCreate(UsuarioBase):
    password: str
    rol_id: UUID


class UsuarioUpdate(BaseModel):
    nombre: Optional[str] = None
    email: Optional[EmailStr] = None
    rol_id: Optional[UUID] = None


class UsuarioResponse(UsuarioBase):
    id: UUID
    rol_id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class UsuarioConRol(UsuarioResponse):
    rol: RolResponse


class ModuloBase(BaseModel):
    nombre: str


class ModuloCreate(ModuloBase):
    pass


class ModuloUpdate(BaseModel):
    nombre: Optional[str] = None


class ModuloResponse(ModuloBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class IndicadorBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    modulo_id: UUID


class IndicadorCreate(IndicadorBase):
    pass


class IndicadorUpdate(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    modulo_id: Optional[UUID] = None


class IndicadorResponse(IndicadorBase):
    id: UUID
    valor_actual: Optional[str] = None
    fecha_ultima_actualizacion: Optional[datetime] = None
    estado: EstadoIndicador
    fecha_publicacion: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class IndicadorConModulo(IndicadorResponse):
    modulo: ModuloResponse


class IndicadorDetail(IndicadorResponse):
    modulo: ModuloResponse
    advertencias: list["AdvertenciaVigenciaResponse"] = []


class HistoricoIndicadorBase(BaseModel):
    indicador_id: UUID
    valor_anterior: Optional[str] = None
    valor_nuevo: Optional[str] = None
    tipo_cambio: TipoCambio


class HistoricoIndicadorResponse(HistoricoIndicadorBase):
    id: UUID
    fecha_cambio: datetime
    usuario_id_cambio: UUID

    class Config:
        from_attributes = True


class HistoricoIndicadorConUsuario(HistoricoIndicadorResponse):
    usuario_cambio: UsuarioResponse


class AprobacionIndicadorBase(BaseModel):
    indicador_id: UUID


class AprobacionIndicadorCreate(AprobacionIndicadorBase):
    pass


class AprobacionIndicadorResponse(AprobacionIndicadorBase):
    id: UUID
    usuario_id_solicitante: UUID
    usuario_id_aprobador1: Optional[UUID] = None
    usuario_id_aprobador2: Optional[UUID] = None
    fecha_solicitud: datetime
    fecha_aprobacion1: Optional[datetime] = None
    fecha_aprobacion2: Optional[datetime] = None
    estado: EstadoAprobacion
    comentarios: Optional[str] = None

    class Config:
        from_attributes = True


class AprobacionDetalle(AprobacionIndicadorResponse):
    indicador: IndicadorConModulo
    solicitante: UsuarioResponse


class AprobacionAccion(BaseModel):
    comentarios: Optional[str] = None


class AdvertenciaVigenciaBase(BaseModel):
    indicador_id: UUID


class AdvertenciaVigenciaCreate(AdvertenciaVigenciaBase):
    pass


class AdvertenciaVigenciaResponse(AdvertenciaVigenciaBase):
    id: UUID
    fecha_advertencia: datetime
    estado: EstadoAdvertencia

    class Config:
        from_attributes = True


class AdvertenciaConIndicador(AdvertenciaVigenciaResponse):
    indicador: IndicadorConModulo


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UsuarioConRol


class TokenData(BaseModel):
    user_id: Optional[UUID] = None


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str


class PaginatedResponse(BaseModel):
    items: list
    total: int
    page: int
    page_size: int
    total_pages: int


IndicadorDetail.model_rebuild()
