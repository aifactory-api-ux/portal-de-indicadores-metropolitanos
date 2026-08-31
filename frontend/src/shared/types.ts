export enum EstadoIndicador {
  BORRADOR = 'borrador',
  PENDIENTE_APROBACION = 'pendiente_aprobacion',
  APROBADO = 'aprobado',
  RECHAZADO = 'rechazado',
}

export enum EstadoAprobacion {
  PENDIENTE1 = 'pendiente1',
  PENDIENTE2 = 'pendiente2',
  APROBADO = 'aprobado',
  RECHAZADO = 'rechazado',
}

export enum TipoCambio {
  CARGA = 'carga',
  EDICION = 'edicion',
  APROBACION = 'aprobacion',
}

export enum EstadoAdvertencia {
  ACTIVA = 'activa',
  RESUELTA = 'resuelta',
}

export interface Usuario {
  id: string;
  nombre: string;
  email: string;
  rol_id: string;
  created_at: string;
  updated_at: string;
}

export interface UsuarioConRol extends Usuario {
  rol: Rol;
}

export interface Rol {
  id: string;
  nombre: string;
  created_at: string;
  updated_at: string;
}

export interface Permiso {
  id: string;
  nombre: string;
  created_at: string;
  updated_at: string;
}

export interface Modulo {
  id: string;
  nombre: string;
  created_at: string;
  updated_at: string;
}

export interface Indicador {
  id: string;
  nombre: string;
  descripcion: string | null;
  modulo_id: string;
  valor_actual: string | null;
  fecha_ultima_actualizacion: string | null;
  estado: EstadoIndicador;
  fecha_publicacion: string | null;
  created_at: string;
  updated_at: string;
}

export interface IndicadorConModulo extends Indicador {
  modulo: Modulo;
}

export interface IndicadorDetail extends Indicador {
  modulo: Modulo;
  advertencias: AdvertenciaVigencia[];
}

export interface HistoricoIndicador {
  id: string;
  indicador_id: string;
  valor_anterior: string | null;
  valor_nuevo: string | null;
  fecha_cambio: string;
  usuario_id_cambio: string;
  tipo_cambio: TipoCambio;
}

export interface HistoricoIndicadorConUsuario extends HistoricoIndicador {
  usuario_cambio: Usuario;
}

export interface AprobacionIndicador {
  id: string;
  indicador_id: string;
  usuario_id_solicitante: string;
  usuario_id_aprobador1: string | null;
  usuario_id_aprobador2: string | null;
  fecha_solicitud: string;
  fecha_aprobacion1: string | null;
  fecha_aprobacion2: string | null;
  estado: EstadoAprobacion;
  comentarios: string | null;
}

export interface AprobacionDetalle extends AprobacionIndicador {
  indicador: IndicadorConModulo;
  solicitante: Usuario;
}

export interface AdvertenciaVigencia {
  id: string;
  indicador_id: string;
  fecha_advertencia: string;
  estado: EstadoAdvertencia;
}

export interface AdvertenciaConIndicador extends AdvertenciaVigencia {
  indicador: IndicadorConModulo;
}

export interface LoginRequest {
  email: string;
  password: string;
}

export interface LoginResponse {
  access_token: string;
  token_type: string;
  user: UsuarioConRol;
}

export interface HealthResponse {
  status: string;
  service: string;
  version: string;
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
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

export interface ModuloCreate {
  nombre: string;
}

export interface ModuloUpdate {
  nombre?: string;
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

export interface AprobacionAccion {
  comentarios?: string;
}

export interface Filters {
  estado?: EstadoIndicador;
  modulo_id?: string;
  page?: number;
  page_size?: number;
}
