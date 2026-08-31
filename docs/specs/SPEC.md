# SPEC.md

## 1. TECHNOLOGY STACK

| Layer | Technology | Version |
|-------|------------|---------|
| Backend Runtime | Python | 3.11 |
| Backend Framework | FastAPI | 0.109.0+ |
| Database | PostgreSQL | 15 |
| ORM | SQLAlchemy | 2.0+ |
| Database Migration | Alembic | 1.13+ |
| Frontend Framework | React | 18 |
| Frontend Build Tool | Vite | 5.0+ |
| Language (Frontend) | TypeScript | 5.3+ |
| UI State Management | React Context + Hooks | - |
| HTTP Client | Axios | 1.6+ |
| Routing | React Router | 6.21+ |
| Charts | Recharts | 2.10+ |
| Form Handling | React Hook Form | 7.49+ |
| Server/Proxy | Nginx | 1.24+ |
| Cache | Redis | 7.0+ |
| Containerization | Docker | 24.0+ |
| Authentication | JWT (python-jose) | 3.3+ |
| Password Hashing | Passlib | 1.7+ |
| Validation | Pydantic | 2.5+ |
| CORS | FastAPI CORS Middleware | - |

## 2. DATA CONTRACTS

### 2.1 Backend Models (Pydantic/SQLAlchemy)

```python
# backend/models/database.py - SQLAlchemy Entities

from sqlalchemy import Column, String, DateTime, ForeignKey, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime
import enum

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

# Usuario Model
class Usuario(BaseModel):
    __tablename__ = "usuario"
    
    nombre = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    rol_id = Column(UUID(as_uuid=True), ForeignKey("rol.id"), nullable=False)
    
    rol = relationship("Rol", back_populates="usuarios")
    historicos = relationship("Historico_Indicador", back_populates="usuario_cambio")
    aprobaciones_solicitadas = relationship("Aprobacion_Indicador", foreign_keys="Aprobacion_Indicador.usuario_id_solicitante", back_populates="solicitante")
    aprobaciones_primera = relationship("Aprobacion_Indicador", foreign_keys="Aprobacion_Indicador.usuario_id_aprobador1", back_populates="aprobador1")
    aprobaciones_segunda = relationship("Aprobacion_Indicador", foreign_keys="Aprobacion_Indicador.usuario_id_aprobador2", back_populates="aprobador2")

# Rol Model
class Rol(BaseModel):
    __tablename__ = "rol"
    
    nombre = Column(String(100), nullable=False, unique=True)  # Funcionario, Aprobador, Admin, Comunicaciones
    
    usuarios = relationship("Usuario", back_populates="rol")
    permisos = relationship("Permiso", secondary="rol_permiso", back_populates="roles")

# Permiso Model
class Permiso(BaseModel):
    __tablename__ = "permiso"
    
    nombre = Column(String(100), nullable=False, unique=True)  # cargar_indicador, aprobar_indicador, gestionar_usuarios, etc.
    
    roles = relationship("Rol", secondary="rol_permiso", back_populates="permisos")

# Rol_Permiso Model (Many-to-Many)
class RolPermiso(BaseModel):
    __tablename__ = "rol_permiso"
    
    rol_id = Column(UUID(as_uuid=True), ForeignKey("rol.id"), primary_key=True)
    permiso_id = Column(UUID(as_uuid=True), ForeignKey("permiso.id"), primary_key=True)
    
    rol = relationship("Rol", back_populates="permisos")
    permiso = relationship("Permiso", back_populates="roles")

# Modulo Model
class Modulo(BaseModel):
    __tablename__ = "modulo"
    
    nombre = Column(String(255), nullable=False)  # Seguridad Ciudadana, Movilidad, Medioambiente, Inversión Pública, Atención Ciudadana
    
    indicadores = relationship("Indicador", back_populates="modulo")

# Indicador Model
class Indicador(BaseModel):
    __tablename__ = "indicador"
    
    nombre = Column(String(255), nullable=False)
    descripcion = Column(String(1000), nullable=True)
    modulo_id = Column(UUID(as_uuid=True), ForeignKey("modulo.id"), nullable=False)
    valor_actual = Column(String(100), nullable=True)
    fecha_ultima_actualizacion = Column(DateTime, nullable=True)
    estado = Column(SQLEnum(EstadoIndicador), default=EstadoIndicador.BORRADOR, nullable=False)
    fecha_publicacion = Column(DateTime, nullable=True)
    
    modulo = relationship("Modulo", back_populates="indicadores")
    historicos = relationship("Historico_Indicador", back_populates="indicador")
    advertencias = relationship("Advertencia_Vigencia", back_populates="indicador")
    aprobacion = relationship("Aprobacion_Indicador", back_populates="indicador", uselist=False)

# Historico_Indicador Model
class Historico_Indicador(BaseModel):
    __tablename__ = "historico_indicador"
    
    indicador_id = Column(UUID(as_uuid=True), ForeignKey("indicador.id"), nullable=False)
    valor_anterior = Column(String(100), nullable=True)
    valor_nuevo = Column(String(100), nullable=True)
    fecha_cambio = Column(DateTime, default=datetime.utcnow, nullable=False)
    usuario_id_cambio = Column(UUID(as_uuid=True), ForeignKey("usuario.id"), nullable=False)
    tipo_cambio = Column(SQLEnum(TipoCambio), nullable=False)
    
    indicador = relationship("Indicador", back_populates="historicos")
    usuario_cambio = relationship("Usuario", back_populates="historicos")

# Aprobacion_Indicador Model
class Aprobacion_Indicador(BaseModel):
    __tablename__ = "aprobacion_indicador"
    
    indicador_id = Column(UUID(as_uuid=True), ForeignKey("indicador.id"), nullable=False)
    usuario_id_solicitante = Column(UUID(as_uuid=True), ForeignKey("usuario.id"), nullable=False)
    usuario_id_aprobador1 = Column(UUID(as_uuid=True), ForeignKey("usuario.id"), nullable=True)
    usuario_id_aprobador2 = Column(UUID(as_uuid=True), ForeignKey("usuario.id"), nullable=True)
    fecha_solicitud = Column(DateTime, default=datetime.utcnow, nullable=False)
    fecha_aprobacion1 = Column(DateTime, nullable=True)
    fecha_aprobacion2 = Column(DateTime, nullable=True)
    estado = Column(SQLEnum(EstadoAprobacion), default=EstadoAprobacion.PENDIENTE1, nullable=False)
    comentarios = Column(String(1000), nullable=True)
    
    indicador = relationship("Indicador", back_populates="aprobacion")
    solicitante = relationship("Usuario", foreign_keys=[usuario_id_solicitante], back_populates="aprobaciones_solicitadas")
    aprobador1 = relationship("Usuario", foreign_keys=[usuario_id_aprobador1], back_populates="aprobaciones_primera")
    aprobador2 = relationship("Usuario", foreign_keys=[usuario_id_aprobador2], back_populates="aprobaciones_segunda")

# Advertencia_Vigencia Model
class Advertencia_Vigencia(BaseModel):
    __tablename__ = "advertencia_vigencia"
    
    indicador_id = Column(UUID(as_uuid=True), ForeignKey("indicador.id"), nullable=False)
    fecha_advertencia = Column(DateTime, default=datetime.utcnow, nullable=False)
    estado = Column(SQLEnum(EstadoAdvertencia), default=EstadoAdvertencia.ACTIVA, nullable=False)
    
    indicador = relationship("Indicador", back_populates="advertencias")
```

### 2.2 Pydantic Schemas (API Request/Response)

```python
# backend/models/schemas.py

from pydantic import BaseModel, EmailStr, Field
from uuid import UUID
from datetime import datetime
from typing import Optional, List
from enum import Enum

# Enums
class EstadoIndicadorEnum(str, Enum):
    BORRADOR = "borrador"
    PENDIENTE_APROBACION = "pendiente_aprobacion"
    APROBADO = "aprobado"
    RECHAZADO = "rechazado"

class EstadoAprobacionEnum(str, Enum):
    PENDIENTE1 = "pendiente1"
    PENDIENTE2 = "pendiente2"
    APROBADO = "aprobado"
    RECHAZADO = "rechazado"

class TipoCambioEnum(str, Enum):
    CARGA = "carga"
    EDICION = "edicion"
    APROBACION = "aprobacion"

class EstadoAdvertenciaEnum(str, Enum):
    ACTIVA = "activa"
    RESUELTA = "resuelta"

# Role and Permission Enums
class RolNombreEnum(str, Enum):
    FUNCIONARIO = "Funcionario"
    APROBADOR = "Aprobador"
    ADMIN = "Admin"
    COMUNICACIONES = "Comunicaciones"

# User Schemas
class UsuarioCreate(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=255)
    email: EmailStr
    password: str = Field(..., min_length=8)
    rol_id: UUID

class UsuarioUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=1, max_length=255)
    email: Optional[EmailStr] = None
    rol_id: Optional[UUID] = None

class UsuarioResponse(BaseModel):
    id: UUID
    nombre: str
    email: str
    rol_id: UUID
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class UsuarioConRol(UsuarioResponse):
    rol_nombre: Optional[str] = None

# Role Schemas
class RolCreate(BaseModel):
    nombre: str = Field(..., max_length=100)

class RolResponse(BaseModel):
    id: UUID
    nombre: str
    
    class Config:
        from_attributes = True

# Permission Schemas
class PermisoCreate(BaseModel):
    nombre: str = Field(..., max_length=100)

class PermisoResponse(BaseModel):
    id: UUID
    nombre: str
    
    class Config:
        from_attributes = True

# Module Schemas
class ModuloCreate(BaseModel):
    nombre: str = Field(..., max_length=255)

class ModuloUpdate(BaseModel):
    nombre: Optional[str] = Field(None, max_length=255)

class ModuloResponse(BaseModel):
    id: UUID
    nombre: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# Indicator Schemas
class IndicadorCreate(BaseModel):
    nombre: str = Field(..., max_length=255)
    descripcion: Optional[str] = Field(None, max_length=1000)
    modulo_id: UUID

class IndicadorUpdate(BaseModel):
    nombre: Optional[str] = Field(None, max_length=255)
    descripcion: Optional[str] = Field(None, max_length=1000)
    modulo_id: Optional[UUID] = None

class IndicadorValorUpdate(BaseModel):
    valor_actual: str = Field(..., max_length=100)

class IndicadorResponse(BaseModel):
    id: UUID
    nombre: str
    descripcion: Optional[str]
    modulo_id: UUID
    valor_actual: Optional[str]
    fecha_ultima_actualizacion: Optional[datetime]
    estado: EstadoIndicadorEnum
    fecha_publicacion: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class IndicadorConModulo(IndicadorResponse):
    modulo_nombre: Optional[str] = None

class IndicadorDetail(IndicadorConModulo):
    tiene_advertencia: bool = False

# Historical Record Schemas
class HistoricoIndicadorCreate(BaseModel):
    indicador_id: UUID
    valor_anterior: Optional[str] = None
    valor_nuevo: str = Field(..., max_length=100)
    tipo_cambio: TipoCambioEnum

class HistoricoIndicadorResponse(BaseModel):
    id: UUID
    indicador_id: UUID
    valor_anterior: Optional[str]
    valor_nuevo: Optional[str]
    fecha_cambio: datetime
    usuario_id_cambio: UUID
    tipo_cambio: TipoCambioEnum
    
    class Config:
        from_attributes = True

class HistoricoIndicadorConUsuario(HistoricoIndicadorResponse):
    usuario_nombre: Optional[str] = None

# Approval Schemas
class AprobacionIndicadorCreate(BaseModel):
    indicador_id: UUID

class AprobacionIndicadorUpdate(BaseModel):
    estado: Optional[EstadoAprobacionEnum] = None
    comentarios: Optional[str] = Field(None, max_length=1000)

class AprobacionIndicadorResponse(BaseModel):
    id: UUID
    indicador_id: UUID
    usuario_id_solicitante: UUID
    usuario_id_aprobador1: Optional[UUID]
    usuario_id_aprobador2: Optional[UUID]
    fecha_solicitud: datetime
    fecha_aprobacion1: Optional[datetime]
    fecha_aprobacion2: Optional[datetime]
    estado: EstadoAprobacionEnum
    comentarios: Optional[str]
    
    class Config:
        from_attributes = True

class AprobacionDetalle(AprobacionIndicadorResponse):
    indicador_nombre: Optional[str] = None
    solicitante_nombre: Optional[str] = None
    aprobador1_nombre: Optional[str] = None
    aprobador2_nombre: Optional[str] = None

# Warning Schemas
class AdvertenciaVigenciaResponse(BaseModel):
    id: UUID
    indicador_id: UUID
    fecha_advertencia: datetime
    estado: EstadoAdvertenciaEnum
    
    class Config:
        from_attributes = True

class AdvertenciaConIndicador(AdvertenciaVigenciaResponse):
    indicador_nombre: Optional[str] = None

# Authentication Schemas
class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    user_id: Optional[UUID] = None
    email: Optional[str] = None
    rol: Optional[str] = None

# Pagination
class PaginatedResponse(BaseModel):
    items: List[Any]
    total: int
    page: int
    page_size: int
    total_pages: int
```

### 2.3 Frontend TypeScript Interfaces

```typescript
// frontend/src/types/api.ts

import { UUID } from 'crypto';

// Enums
export enum EstadoIndicador {
  BORRADOR = "borrador",
  PENDIENTE_APROBACION = "pendiente_aprobacion",
  APROBADO = "aprobado",
  RECHAZADO = "rechazado"
}

export enum EstadoAprobacion {
  PENDIENTE1 = "pendiente1",
  PENDIENTE2 = "pendiente2",
  APROBADO = "aprobado",
  RECHAZADO = "rechazado"
}

export enum TipoCambio {
  CARGA = "carga",
  EDICION = "edicion",
  APROBACION = "aprobacion"
}

export enum EstadoAdvertencia {
  ACTIVA = "activa",
  RESUELTA = "resuelta"
}

export enum RolNombre {
  FUNCIONARIO = "Funcionario",
  APROBADOR = "Aprobador",
  ADMIN = "Admin",
  COMUNICACIONES = "Comunicaciones"
}

// User Types
export interface Usuario {
  id: string;
  nombre: string;
  email: string;
  rol_id: string;
  created_at: string;
  updated_at: string;
}

export interface UsuarioCreate {
  nombre: string;
  email: string;
  password: string;
  rol_id: string;
}

export interface UsuarioUpdate {
  nombre?: string;
  email?: string;
  rol_id?: string;
}

export interface UsuarioConRol extends Usuario {
  rol_nombre?: string;
}

// Role Types
export interface Rol {
  id: string;
  nombre: string;
}

export interface RolCreate {
  nombre: string;
}

// Permission Types
export interface Permiso {
  id: string;
  nombre: string;
}

// Module Types
export interface Modulo {
  id: string;
  nombre: string;
  created_at: string;
  updated_at: string;
}

export interface ModuloCreate {
  nombre: string;
}

export interface ModuloUpdate {
  nombre?: string;
}

// Indicator Types
export interface Indicador {
  id: string;
  nombre: string;
  descripcion?: string;
  modulo_id: string;
  valor_actual?: string;
  fecha_ultima_actualizacion?: string;
  estado: EstadoIndicador;
  fecha_publicacion?: string;
  created_at: string;
  updated_at: string;
}

export interface IndicadorCreate {
  nombre: string;
  descripcion?: string;
  modulo_id: string;
}

export interface IndicadorUpdate {
  nombre?: string;
  descripcion?: string;
  modulo_id?: string;
}

export interface IndicadorValorUpdate {
  valor_actual: string;
}

export interface IndicadorConModulo extends Indicador {
  modulo_nombre?: string;
}

export interface IndicadorDetail extends IndicadorConModulo {
  tiene_advertencia: boolean;
}

// Historical Types
export interface HistoricoIndicador {
  id: string;
  indicador_id: string;
  valor_anterior?: string;
  valor_nuevo?: string;
  fecha_cambio: string;
  usuario_id_cambio: string;
  tipo_cambio: TipoCambio;
}

export interface HistoricoIndicadorConUsuario extends HistoricoIndicador {
  usuario_nombre?: string;
}

// Approval Types
export interface AprobacionIndicador {
  id: string;
  indicador_id: string;
  usuario_id_solicitante: string;
  usuario_id_aprobador1?: string;
  usuario_id_aprobador2?: string;
  fecha_solicitud: string;
  fecha_aprobacion1?: string;
  fecha_aprobacion2?: string;
  estado: EstadoAprobacion;
  comentarios?: string;
}

export interface AprobacionDetalle extends AprobacionIndicador {
  indicador_nombre?: string;
  solicitante_nombre?: string;
  aprobador1_nombre?: string;
  aprobador2_nombre?: string;
}

// Warning Types
export interface AdvertenciaVigencia {
  id: string;
  indicador_id: string;
  fecha_advertencia: string;
  estado: EstadoAdvertencia;
}

export interface AdvertenciaConIndicador extends AdvertenciaVigencia {
  indicador_nombre?: string;
}

// Auth Types
export interface LoginRequest {
  email: string;
  password: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
}

// Pagination Types
export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}
```

## 3. API ENDPOINTS

### 3.1 Authentication Endpoints

| Method | Path | Request Body | Response | Description |
|--------|------|--------------|----------|-------------|
| POST | /api/v1/auth/login | LoginRequest | TokenResponse | User login, returns JWT |
| POST | /api/v1/auth/logout | - | {message: string} | User logout (invalidate token) |
| GET | /api/v1/auth/me | - | UsuarioResponse | Get current user info |
| POST | /api/v1/auth/refresh | - | TokenResponse | Refresh JWT token |

### 3.2 Public Portal Endpoints (No Auth Required)

| Method | Path | Request Body | Response | Description |
|--------|------|--------------|----------|-------------|
| GET | /api/v1/public/modulos | - | Modulo[] | List all modules for public portal |
| GET | /api/v1/public/modulos/{modulo_id}/indicadores | - | IndicadorConModulo[] | List approved indicators by module |
| GET | /api/v1/public/indicadores/{indicador_id} | - | IndicadorDetail | Get indicator detail with warning status |
| GET | /api/v1/public/indicadores/{indicador_id}/historico | - | HistoricoIndicadorConUsuario[] | Get indicator history |
| GET | /api/v1/public/export/modulo/{modulo_id}/pdf | - | File (PDF) | Export module to PDF |
| GET | /api/v1/public/export/modulo/{modulo_id}/csv | - | File (CSV) | Export module data to CSV |
| GET | /api/v1/public/export/indicador/{indicador_id}/pdf | - | File (PDF) | Export single indicator to PDF |

### 3.3 Indicators Management Endpoints (Authenticated)

| Method | Path | Request Body | Response | Description |
|--------|------|--------------|----------|-------------|
| GET | /api/v1/indicadores | - | PaginatedResponse<IndicadorConModulo> | List all indicators (filtered by role) |
| GET | /api/v1/indicadores/{indicador_id} | - | IndicadorResponse | Get indicator by ID |
| POST | /api/v1/indicadores | IndicadorCreate | IndicadorResponse | Create new indicator |
| PUT | /api/v1/indicadores/{indicador_id} | IndicadorUpdate | IndicadorResponse | Update indicator metadata |
| PATCH | /api/v1/indicadores/{indicador_id}/valor | IndicadorValorUpdate | IndicadorResponse | Update indicator value |
| DELETE | /api/v1/indicadores/{indicador_id} | - | {message: string} | Delete indicator |
| GET | /api/v1/indicadores/{indicador_id}/historico | - | HistoricoIndicadorConUsuario[] | Get indicator change history |
| POST | /api/v1/indicadores/{indicador_id}/enviar-aprobacion | - | AprobacionIndicadorResponse | Submit indicator for approval |
| POST | /api/v1/indicadores/{indicador_id}/advertencias | - | AdvertenciaVigenciaResponse | Check/generate data staleness warning |

### 3.4 Approval Workflow Endpoints (Authenticated)

| Method | Path | Request Body | Response | Description |
|--------|------|--------------|----------|-------------|
| GET | /api/v1/aprobaciones | - | PaginatedResponse<AprobacionDetalle> | List all approval requests |
| GET | /api/v1/aprobaciones/pendientes | - | AprobacionDetalle[] | List pending approvals for current user |
| GET | /api/v1/aprobaciones/{aprobacion_id} | - | AprobacionDetalle | Get approval detail |
| POST | /api/v1/aprobaciones/{aprobacion_id}/aprobar | {comentarios?: string} | AprobacionIndicadorResponse | Approve (first or second level) |
| POST | /api/v1/aprobaciones/{aprobacion_id}/rechazar | {comentarios: string} | AprobacionIndicadorResponse | Reject approval request |

### 3.5 Modules Management Endpoints (Authenticated)

| Method | Path | Request Body | Response | Description |
|--------|------|--------------|----------|-------------|
| GET | /api/v1/modulos | - | Modulo[] | List all modules |
| GET | /api/v1/modulos/{modulo_id} | - | ModuloResponse | Get module by ID |
| POST | /api/v1/modulos | ModuloCreate | ModuloResponse | Create new module |
| PUT | /api/v1/modulos/{modulo_id} | ModuloUpdate | ModuloResponse | Update module |
| DELETE | /api/v1/modulos/{modulo_id} | - | {message: string} | Delete module |

### 3.6 Users Management Endpoints (Admin Only)

| Method | Path | Request Body | Response | Description |
|--------|------|--------------|----------|-------------|
| GET | /api/v1/usuarios | - | PaginatedResponse<UsuarioConRol> | List all users |
| GET | /api/v1/usuarios/{usuario_id} | - | UsuarioResponse | Get user by ID |
| POST | /api/v1/usuarios | UsuarioCreate | UsuarioResponse | Create new user |
| PUT | /api/v1/usuarios/{usuario_id} | UsuarioUpdate | UsuarioResponse | Update user |
| DELETE | /api/v1/usuarios/{usuario_id} | - | {message: string} | Delete user |
| PATCH | /api/v1/usuarios/{usuario_id}/password | {password: string} | {message: string} | Reset user password |

### 3.7 Roles & Permissions Management Endpoints (Admin Only)

| Method | Path | Request Body | Response | Description |
|--------|------|--------------|----------|-------------|
| GET | /api/v1/roles | - | Rol[] | List all roles |
| POST | /api/v1/roles | RolCreate | RolResponse | Create new role |
| DELETE | /api/v1/roles/{rol_id} | - | {message: string} | Delete role |
| GET | /api/v1/permisos | - | Permiso[] | List all permissions |
| POST | /api/v1/permisos | PermisoCreate | PermisoResponse | Create new permission |
| GET | /api/v1/roles/{rol_id}/permisos | - | Permiso[] | Get permissions for role |
| PUT | /api/v1/roles/{rol_id}/permisos | {permiso_ids: string[]} | RolResponse | Assign permissions to role |

### 3.8 Audit/History Endpoints (Admin/Aprobador)

| Method | Path | Request Body | Response | Description |
|--------|------|--------------|----------|-------------|
| GET | /api/v1/auditoria/historico | - | PaginatedResponse<HistoricoIndicadorConUsuario> | List all history records |
| GET | /api/v1/auditoria/historico/indicador/{indicador_id} | - | HistoricoIndicadorConUsuario[] | Get history for specific indicator |
| GET | /api/v1/auditoria/advertencias | - | AdvertenciaConIndicador[] | List all active warnings |

### 3.9 Export/Report Endpoints (Comunicaciones/Admin)

| Method | Path | Request Body | Response | Description |
|--------|------|--------------|----------|-------------|
| GET | /api/v1/reportes/modulo/{modulo_id} | - | File (PDF) | Generate module report |
| GET | /api/v1/reportes/indicador/{indicador_id} | - | File (PDF) | Generate indicator report |
| GET | /api/v1/reportes/indicadores | - | File (PDF) | Generate full indicators report |

## 4. FILE STRUCTURE

```
portal-indicadores/
├── docker-compose.yml
├── .env.example
├── .gitignore
├── nginx.conf
├── run.sh
│
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── alembic.ini
│   ├── main.py                          # FastAPI application entry point
│   ├── config.py                        # Configuration and environment variables
│   │
│   ├── models/                         # SQLAlchemy models
│   │   ├── __init__.py
│   │   ├── database.py                 # Database connection and Base
│   │   ├── schemas.py                  # Pydantic schemas
│   │   └── enums.py                    # Enum definitions
│   │
│   ├── api/                            # API routes
│   │   ├── __init__.py
│   │   ├── deps.py                     # Dependencies (auth, pagination, etc.)
│   │   │
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── auth.py                 # Authentication endpoints
│   │   │   ├── indicadores.py          # Indicator CRUD endpoints
│   │   │   ├── modulos.py              # Module CRUD endpoints
│   │   │   ├── aprobaciones.py         # Approval workflow endpoints
│   │   │   ├── usuarios.py             # User management endpoints
│   │   │   ├── roles.py                # Role management endpoints
│   │   │   ├── auditoria.py             # Audit/history endpoints
│   │   │   ├── reportes.py             # PDF/CSV export endpoints
│   │   │   └── public.py               # Public portal endpoints
│   │   │
│   │   └── services/
│   │       ├── __init__.py
│   │       ├── auth_service.py         # Authentication logic
│   │       ├── indicador_service.py    # Indicator business logic
│   │       ├── aprobacion_service.py   # Approval workflow logic
│   │       ├── vigencia_service.py     # Data staleness warning logic
│   │       ├── export_service.py       # PDF/CSV generation
│   │       └── usuario_service.py      # User management logic
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   ├── security.py                # Password hashing, JWT creation
│   │   ├── permissions.py              # Role-based access control
│   │   └── exceptions.py               # Custom exceptions
│   │
│   ├── db/
│   │   ├── __init__.py
│   │   └── seed_data.py                # Initial data seeding
│   │
│   └── migrations/                     # Alembic migrations
│       ├── env.py
│       ├── script.py.mako
│       └── versions/
│
└── frontend/
    ├── Dockerfile
    ├── package.json
    ├── tsconfig.json
    ├── vite.config.ts
    ├── index.html
    ├── .env.example
    │
    ├── src/
    │   ├── main.tsx                     # React entry point
    │   ├── App.tsx                      # Main app component with routing
    │   ├── vite-env.d.ts
    │   │
    │   ├── styles/
    │   │   ├── tokens.ts                # Design tokens (verbatim from UI/UX contract)
    │   │   ├── global.css               # Global styles
    │   │   └── index.css
    │   │
    │   ├── components/
    │   │   ├── ui/                      # Base UI components
    │   │   │   ├── Header.tsx           # Navegación Principal
    │   │   │   ├── Footer.tsx           # Footer institucional
    │   │   │   ├── Button.tsx           # Botón CTA
    │   │   │   ├── Card.tsx             # Tarjeta de Indicador
    │   │   │   ├── BarChart.tsx         # Gráfico de Barras
    │   │   │   ├── LineChart.tsx        # Gráfico de Líneas
    │   │   │   ├── StatusBadge.tsx      # Semáforo de Estado
    │   │   │   ├── Input.tsx            # Formularios e Inputs
    │   │   │   ├── Select.tsx           # Selector de opciones
    │   │   │   ├── DatePicker.tsx       # Selector de fecha
    │   │   │   ├── DataTable.tsx        # Tabla de Datos
    │   │   │   ├── Alert.tsx            # Alertas y Mensajes
    │   │   │   ├── Modal.tsx            # Modal/Diálogo
    │   │   │   ├── Pagination.tsx       # Paginación
    │   │   │   ├── Breadcrumbs.tsx      # Navegación de migas de pan
    │   │   │   ├── Spinner.tsx          # Indicador de carga
    │   │   │   └── index.ts             # Barrel export
    │   │   │
    │   │   └── layout/
    │   │       ├── PublicLayout.tsx     # Layout for public portal
    │   │       └── AdminLayout.tsx      # Layout for internal panel
    │   │
    │   ├── pages/
    │   │   ├── public/
    │   │   │   ├── Home.tsx             # Portal Público - Página Principal
    │   │   │   ├── ModuloDetail.tsx     # Portal Público - Módulo de Indicadores
    │   │   │   └── IndicadorDetail.tsx  # Portal Público - Detalle de Indicador
    │   │   │
    │   │   ├── auth/
    │   │   │   └── Login.tsx            # Login Panel Interno
    │   │   │
    │   │   └── admin/
    │   │       ├── Dashboard.tsx        # Dashboard Interno
    │   │       ├── IndicadoresList.tsx  # Listado de indicadores
    │   │       ├── IndicadorForm.tsx    # Carga/Edición de Datos
    │   │       ├── AprobacionesList.tsx # Revisión y Aprobación
    │   │       ├── UsuariosList.tsx     # Gestión de Usuarios
    │   │       ├── AuditoriaList.tsx    # Registro de Auditoría
    │   │       ├── ModulosList.tsx     # Gestión de Módulos
    │   │       └── Reportes.tsx        # Generación de Reportes
    │   │
    │   ├── hooks/
    │   │   ├── useAuth.ts               # Authentication hook
    │   │   ├── useIndicadores.ts        # Indicators data hook
    │   │   ├── useModulos.ts            # Modules data hook
    │   │   ├── useAprobaciones.ts       # Approvals data hook
    │   │   ├── useUsuarios.ts          # Users data hook
    │   │   └── useExport.ts             # Export functionality hook
    │   │
    │   ├── services/
    │   │   ├── api.ts                   # Axios instance configuration
    │   │   ├── auth.service.ts          # Auth API calls
    │   │   ├── indicadores.service.ts   # Indicators API calls
    │   │   ├── modulos.service.ts      # Modules API calls
    │   │   ├── aprobaciones.service.ts  # Approvals API calls
    │   │   ├── usuarios.service.ts      # Users API calls
    │   │   ├── auditoria.service.ts     # Audit API calls
    │   │   └── export.service.ts        # Export API calls
    │   │
    │   ├── context/
    │   │   ├── AuthContext.tsx         # Auth context provider
    │   │   └── NotificationContext.tsx  # Toast/notification context
    │   │
    │   ├── types/
    │   │   ├── api.ts                   # API types
    │   │   └── index.ts                # Re-exports
    │   │
    │   ├── utils/
    │   │   ├── date.utils.ts            # Date formatting utilities
    │   │   ├── validation.utils.ts     # Form validation utilities
    │   │   └── export.utils.ts         # Export utilities
    │   │
    │   └── constants/
    │       ├── api.constants.ts        # API endpoint constants
    │       └── roles.constants.ts      # Role definitions
    │
    └── public/
        └── favicon.ico
```

### PORT TABLE

| Service | Listening Port | Host Port | Path |
|---------|----------------|-----------|------|
| backend-api | 8000 (internal) | 23000 | backend/ |
| frontend-public | 3000 (internal) | 23001 | frontend/ |
| postgres | 5432 (internal) | 25432 | - |
| redis | 6379 (internal) | 26379 | - |
| nginx | 80 (internal) | 80 | - |

## 5. ENVIRONMENT VARIABLES

### Backend Configuration

| Variable | Type | Description | Example Value |
|----------|------|-------------|---------------|
| DATABASE_URL | string | PostgreSQL connection string | postgresql://user:pass@postgres:5432/indicadores |
| REDIS_URL | string | Redis connection string | redis://redis:6379/0 |
| SECRET_KEY | string | JWT signing key (min 32 chars) | your-secret-key-min-32-chars-long |
| ALGORITHM | string | JWT algorithm | HS256 |
| ACCESS_TOKEN_EXPIRE_MINUTES | int | Token expiration time | 60 |
| CORS_ORIGINS | string | Allowed origins (comma-separated) | http://localhost:23001,http://localhost |
| ENVIRONMENT | string | Environment name | development |
| LOG_LEVEL | string | Logging level | INFO |

### Frontend Configuration

| Variable | Type | Description | Example Value |
|----------|------|-------------|---------------|
| VITE_API_URL | string | Backend API base URL | http://localhost:23000/api/v1 |
| VITE_PUBLIC_API_URL | string | Public API base URL | http://localhost:23000/api/v1/public |

## 6. IMPORT CONTRACTS

### Backend Main Entry

```python
# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api.routes import auth, indicadores, modulos, aprobaciones, usuarios, roles, auditoria, reportes, public
from backend.models.database import engine, Base
from backend.config import settings
```

### Backend Services

```python
# backend/api/deps.py
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from backend.core.security import verify_token
from backend.models.schemas import TokenData, UsuarioResponse

# Export: get_current_user, get_current_active_user, require_permission
```

### Frontend API Service

```typescript
// frontend/src/services/api.ts
import axios from 'axios';

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL,
  headers: { 'Content-Type': 'application/json' }
});

export const publicApi = axios.create({
  baseURL: import.meta.env.VITE_PUBLIC_API_URL,
  headers: { 'Content-Type': 'application/json' }
});
```

### Frontend Tokens Import

```typescript
// All components must import tokens from:
import { tokens } from '../styles/tokens';

// Usage: tokens.colors.primary_blue, tokens.typography.font_size_h1, etc.
```

## 7. FRONTEND STATE & COMPONENT CONTRACTS

### 7.1 React Hooks

```typescript
// useAuth hook
useAuth() → {
  user: Usuario | null
  isAuthenticated: boolean
  isLoading: boolean
  login: (email: string, password: string) => Promise<void>
  logout: () => void
  error: string | null
}

// useIndicadores hook (public portal)
useIndicadores(moduloId?: string) → {
  indicadores: IndicadorConModulo[]
  isLoading: boolean
  error: string | null
  refetch: () => void
}

// useIndicadorDetail hook
useIndicadorDetail(indicadorId: string) → {
  indicador: IndicadorDetail | null
  historico: HistoricoIndicadorConUsuario[]
  isLoading: boolean
  error: string | null
}

// useIndicadoresAdmin hook (internal panel)
useIndicadoresAdmin(filters?: { estado?: EstadoIndicador, modulo_id?: string, page?: number }) → {
  indicadores: IndicadorConModulo[]
  total: number
  page: number
  pageSize: number
  isLoading: boolean
  error: string | null
  createIndicador: (data: IndicadorCreate) => Promise<Indicador>
  updateIndicador: (id: string, data: IndicadorUpdate) => Promise<Indicador>
  updateValor: (id: string, valor: string) => Promise<Indicador>
  deleteIndicador: (id: string) => Promise<void>
  enviarAprobacion: (id: string) => Promise<AprobacionIndicador>
}

// useModulos hook
useModulos() → {
  modulos: Modulo[]
  isLoading: boolean
  error: string | null
  createModulo: (data: ModuloCreate) => Promise<Modulo>
  updateModulo: (id: string, data: ModuloUpdate) => Promise<Modulo>
  deleteModulo: (id: string) => Promise<void>
}

// useAprobaciones hook
useAprobaciones() → {
  aprobaciones: AprobacionDetalle[]
  pendientes: AprobacionDetalle[]
  isLoading: boolean
  error: string | null
  aprobar: (aprobacionId: string, comentarios?: string) => Promise<void>
  rechazar: (aprobacionId: string, comentarios: string) => Promise<void>
}

// useUsuarios hook (admin)
useUsuarios() → {
  usuarios: UsuarioConRol[]
  isLoading: boolean
  error: string | null
  createUsuario: (data: UsuarioCreate) => Promise<Usuario>
  updateUsuario: (id: string, data: UsuarioUpdate) => Promise<Usuario>
  deleteUsuario: (id: string) => Promise<void>
}

// useAuditoria hook
useAuditoria(indicadorId?: string) → {
  historico: HistoricoIndicadorConUsuario[]
  advertencias: AdvertenciaConIndicador[]
  isLoading: boolean
  error: string | null
}

// useExport hook
useExport() → {
  exportModuloPDF: (moduloId: string) => Promise<Blob>
  exportModuloCSV: (moduloId: string) => Promise<Blob>
  exportIndicadorPDF: (indicadorId: string) => Promise<Blob>
  isExporting: boolean
}
```

### 7.2 Reusable Components Props

```typescript
// Button component
interface ButtonProps {
  variant: 'primary' | 'secondary' | 'danger' | 'ghost'
  size?: 'sm' | 'md' | 'lg'
  children: React.ReactNode
  onClick?: () => void
  type?: 'button' | 'submit' | 'reset'
  disabled?: boolean
  isLoading?: boolean
  className?: string
  fullWidth?: boolean
}

// Card (Indicador) component
interface CardProps {
  indicador: IndicadorConModulo
  onClick?: () => void
  showWarning?: boolean
  className?: string
}

// Header component
interface HeaderProps {
  variant: 'public' | 'admin'
  user?: Usuario | null
  onLogout?: () => void
  onMenuToggle?: () => void
}

// Footer component
interface FooterProps {
  variant: 'public'
}

// Input component
interface InputProps {
  name: string
  label?: string
  type?: 'text' | 'email' | 'password' | 'number' | 'date'
  value: string | number
  onChange: (value: string) => void
  error?: string
  required?: boolean
  disabled?: boolean
  placeholder?: string
  className?: string
}

// Select component
interface SelectProps {
  name: string
  label?: string
  value: string
  options: { value: string; label: string }[]
  onChange: (value: string) => void
  error?: string
  required?: boolean
  disabled?: boolean
  placeholder?: string
  className?: string
}

// DataTable component
interface DataTableProps<T> {
  columns: { key: string; header: string; render?: (item: T) => React.ReactNode }[]
  data: T[]
  onRowClick?: (item: T) => void
  isLoading?: boolean
  pagination?: {
    page: number
    pageSize: number
    total: number
    onPageChange: (page: number) => void
  }
  emptyMessage?: string
}

// Modal component
interface ModalProps {
  isOpen: boolean
  onClose: () => void
  title: string
  children: React.ReactNode
  footer?: React.ReactNode
  size?: 'sm' | 'md' | 'lg'
}

// Alert component
interface AlertProps {
  variant: 'success' | 'error' | 'warning' | 'info'
  message: string
  onClose?: () => void
  className?: string
}

// Pagination component
interface PaginationProps {
  currentPage: number
  totalPages: number
  onPageChange: (page: number) => void
  className?: string
}

// StatusBadge (Semáforo) component
interface StatusBadgeProps {
  estado: EstadoIndicador
  showLabel?: boolean
  className?: string
}

// BarChart component
interface BarChartProps {
  data: { name: string; value: number }[]
  title?: string
  xAxisLabel?: string
  yAxisLabel?: string
  className?: string
}

// LineChart component
interface LineChartProps {
  data: { date: string; value: number }[]
  title?: string
  xAxisLabel?: string
  yAxisLabel?: string
  className?: string
}

// Breadcrumbs component
interface BreadcrumbsProps {
  items: { label: string; href?: string }[]
  className?: string
}
```

## 8. FILE EXTENSION CONVENTION

- **Frontend Language**: TypeScript (all `.tsx` and `.ts` files, no `.js` or `.jsx`)
- **Entry Point**: `/src/main.tsx` (imported in `index.html` via `<script src="/src/main.tsx">`)
- **All React components**: `.tsx` extension (never `.jsx`)
- **All TypeScript files**: `.ts` extension

## 9. DESIGN TOKENS

```typescript
// frontend/src/styles/tokens.ts

export const tokens = {
  colors: {
    primary_blue: '#003DA5',
    neutral_white: '#FFFFFF',
    accent_red: '#D52B1E',
    neutral_gray_light: '#F2F2F2',
    status_green: '#28A745',
    status_yellow: '#FFC107',
    text_dark: '#333333',
    text_light: '#666666',
  },
  typography: {
    font_family_base: 'Inter, sans-serif',
    font_size_base: '16px',
    font_size_h1: '36px',
    font_size_h2: '28px',
    font_size_h3: '22px',
    font_size_small: '14px',
    line_height_base: '1.5',
    font_weight_regular: '400',
    font_weight_medium: '500',
    font_weight_bold: '700',
  },
  spacing: {
    xxs: '4px',
    xs: '8px',
    sm: '16px',
    md: '24px',
    lg: '32px',
    xl: '48px',
    xxl: '64px',
  },
  radii: {
    none: '0px',
    sm: '4px',
    md: '8px',
    lg: '12px',
  },
  shadows: {
    sm: '0px 1px 3px rgba(0, 0, 0, 0.1)',
    md: '0px 4px 6px rgba(0, 0, 0, 0.1)',
  },
  icon_image_style: {
    icon_style: 'Íconos de línea (outline) simples y reconocibles, para mantener la claridad y la ligereza visual.',
    image_style: 'Imágenes mínimas, enfocadas en gráficos de datos claros y directos.',
  },
  motion_interaction: {
    duration_short: '0.15s',
    duration_medium: '0.3s',
    easing_ease_in_out: 'cubic-bezier(0.4, 0, 0.2, 1)',
    interaction_feedback: 'Estados de hover y focus claros para todos los elementos interactivos, esenciales para la accesibilidad y la usabilidad.',
  },
};
```

## 10. FUNCTIONAL REQUIREMENTS COVERAGE

| Requirement | Implementation | Files |
|-------------|----------------|-------|
| Portal Público de Consulta (acceso libre) | Public API endpoints without authentication; PublicLayout with Header/Footer | `backend/api/routes/public.py`, `frontend/src/pages/public/`, `frontend/src/components/layout/PublicLayout.tsx` |
| Módulos de indicadores (5 módulos) | Modulo model and CRUD; display as cards on home page | `backend/models/database.py:Modulo`, `backend/api/routes/modulos.py`, `frontend/src/pages/public/Home.tsx` |
| Indicadores por módulo | indicador_id → modulo_id relationship; filtered list endpoint | `backend/api/routes/public.py:get_modulo_indicadores`, `frontend/src/pages/public/ModuloDetail.tsx` |
| Detalle de indicador con gráfico | Individual indicator page with Recharts visualization | `frontend/src/pages/public/IndicadorDetail.tsx`, `frontend/src/components/ui/BarChart.tsx`, `frontend/src/components/ui/LineChart.tsx` |
| Fecha de última actualización | fecha_ultima_actualizacion field on Indicador; displayed on all views | `backend/models/database.py:Indicador`, `frontend/src/components/ui/Card.tsx` |
| Advertencia dato desactualizado (>45 días) | VigenciaService checks days since update; Advertencia_Vigencia table | `backend/api/services/vigencia_service.py`, `frontend/src/components/ui/Alert.tsx` |
| Semáforo de estado (verde/amarillo/rojo) | StatusBadge component with EstadoIndicador mapping | `frontend/src/components/ui/StatusBadge.tsx` |
| Exportar módulo a PDF | ExportService generates PDF via reportlab/jinja2 | `backend/api/services/export_service.py`, `backend/api/routes/reportes.py` |
| Exportar módulo a CSV | CSV generation from indicator data | `backend/api/services/export_service.py`, `backend/api/routes/public.py` |
| Panel Interno de Gestión (login requerido) | Protected routes with JWT authentication; AdminLayout | `backend/api/routes/auth.py`, `frontend/src/pages/auth/Login.tsx`, `frontend/src/components/layout/AdminLayout.tsx` |
| Carga de datos de indicador | IndicadorValorUpdate PATCH endpoint; form in admin panel | `backend/api/routes/indicadores.py:update_valor`, `frontend/src/pages/admin/IndicadorForm.tsx` |
| Envío para revisión | Submit to approval workflow endpoint | `backend/api/routes/indicadores.py:enviar_aprobacion`, `frontend/src/hooks/useIndicadoresAdmin.ts` |
| Flujo de aprobación (doble validación) | Aprobacion_Indicador model with two approval stages | `backend/api/services/aprobacion_service.py`, `backend/api/routes/aprobaciones.py` |
| Aprobador 1 y Aprobador 2 | usuario_id_aprobador1/aprobador2 fields; estado progression | `backend/models/database.py:Aprobacion_Indicador`, `frontend/src/pages/admin/AprobacionesList.tsx` |
| Rechazo con comentarios | Required comentarios on reject action | `backend/api/routes/aprobaciones.py:rechazar`, `frontend/src/components/ui/Modal.tsx` |
| Sistema de autenticación propio | JWT-based auth with password hashing | `backend/core/security.py`, `backend/api/routes/auth.py` |
| Roles: Funcionario, Aprobador, Admin, Comunicaciones | Rol model with enum; RBAC middleware | `backend/models/database.py:Rol`, `backend/core/permissions.py` |
| Permisos: cargar_indicador, aprobar_indicador, etc. | Permiso model and Rol_Permiso many-to-many | `backend/models/database.py:Permiso`, `backend/models/database.py:RolPermiso` |
| Gestión de usuarios y permisos (Admin) | Full CRUD for users, roles, permissions | `backend/api/routes/usuarios.py`, `backend/api/routes/roles.py`, `frontend/src/pages/admin/UsuariosList.tsx` |
| Registro de auditoría (histórico) | Historico_Indicador records all changes with usuario_id_cambio | `backend/models/database.py:Historico_Indicador`, `backend/api/routes/auditoria.py`, `frontend/src/pages/admin/AuditoriaList.tsx` |
| WCAG 2.1 AA accesibilidad | Semantic HTML, focus states, contrast ratios via tokens | All `frontend/src/components/ui/*.tsx`, `frontend/src/styles/tokens.ts` |
| Diseño institucional (azul #003DA5) | tokens.colors.primary_blue used everywhere | All components import from `tokens.ts` |
| Tipografía Inter, mínimo 16px | tokens.typography applied globally | `frontend/src/styles/global.css`, `frontend/src/styles/tokens.ts` |
| Responsive design (mobile/tablet/desktop) | CSS Grid/Flex with breakpoints; mobile-first approach | `frontend/src/styles/global.css`, each page component |
| Navegación principal (Header) | Header component with logo, nav links, user menu | `frontend/src/components/ui/Header.tsx` |
| Breadcrumbs (migas de pan) | Breadcrumbs component on inner pages | `frontend/src/components/ui/Breadcrumbs.tsx`, `frontend/src/pages/public/ModuloDetail.tsx`, `frontend/src/pages/public/IndicadorDetail.tsx` |
| Tabla de datos con paginación | DataTable component with pagination props | `frontend/src/components/ui/DataTable.tsx`, `frontend/src/pages/admin/IndicadoresList.tsx` |
| Formularios con validación | React Hook Form with error display | `frontend/src/pages/admin/IndicadorForm.tsx`, `frontend/src/components/ui/Input.tsx` |
| Alertas y mensajes | Alert component with success/error/warning variants | `frontend/src/components/ui/Alert.tsx` |
| Modal para confirmaciones | Modal component for approve/reject dialogs | `frontend/src/components/ui/Modal.tsx` |
| Footer institucional | Footer component with institution info and links | `frontend/src/components/ui/Footer.tsx` |
| Docker containerization | Dockerfile for backend and frontend; docker-compose | `backend/Dockerfile`, `frontend/Dockerfile`, `docker-compose.yml` |
| PostgreSQL persistencia | SQLAlchemy with PostgreSQL dialect | `backend/models/database.py`, `backend/config.py` |
| Redis cache (opcional) | Redis integration for session/token caching | `backend/config.py`, `backend/core/security.py` |
| Conexión a Nube Gubernamental Autorizada | Deployment configuration in docker-compose | `docker-compose.yml`, `nginx.conf` |