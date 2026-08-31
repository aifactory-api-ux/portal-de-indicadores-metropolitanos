import axios, { AxiosInstance, AxiosError } from 'axios';
import { apiConfig } from './config';
import type {
  LoginRequest,
  LoginResponse,
  Usuario,
  UsuarioConRol,
  UsuarioCreate,
  UsuarioUpdate,
  Rol,
  Modulo,
  ModuloCreate,
  ModuloUpdate,
  Indicador,
  IndicadorConModulo,
  IndicadorCreate,
  IndicadorUpdate,
  IndicadorValorUpdate,
  IndicadorDetail,
  HistoricoIndicador,
  HistoricoIndicadorConUsuario,
  AprobacionIndicador,
  AprobacionDetalle,
  AprobacionAccion,
  AdvertenciaVigencia,
  AdvertenciaConIndicador,
  HealthResponse,
  PaginatedResponse,
  Filters,
} from './types';

class ApiClient {
  private client: AxiosInstance;
  private token: string | null = null;

  constructor() {
    this.client = axios.create(apiConfig);
    this.setupInterceptors();
  }

  private setupInterceptors(): void {
    this.client.interceptors.request.use(
      (config) => {
        if (this.token) {
          config.headers.Authorization = `Bearer ${this.token}`;
        }
        return config;
      },
      (error) => Promise.reject(error)
    );

    this.client.interceptors.response.use(
      (response) => response,
      (error: AxiosError) => {
        if (error.response?.status === 401) {
          this.token = null;
          localStorage.removeItem('auth_token');
        }
        return Promise.reject(error);
      }
    );
  }

  setToken(token: string): void {
    this.token = token;
    localStorage.setItem('auth_token', token);
  }

  clearToken(): void {
    this.token = null;
    localStorage.removeItem('auth_token');
  }

  getToken(): string | null {
    if (!this.token) {
      this.token = localStorage.getItem('auth_token');
    }
    return this.token;
  }

  async healthCheck(): Promise<HealthResponse> {
    const response = await this.client.get<HealthResponse>('/health');
    return response.data;
  }

  async login(credentials: LoginRequest): Promise<LoginResponse> {
    const response = await this.client.post<LoginResponse>('/auth/login', credentials);
    this.setToken(response.data.access_token);
    return response.data;
  }

  async logout(): Promise<void> {
    this.clearToken();
  }

  async getCurrentUser(): Promise<UsuarioConRol> {
    const response = await this.client.get<UsuarioConRol>('/auth/me');
    return response.data;
  }

  async getUsuarios(params?: { page?: number; page_size?: number }): Promise<PaginatedResponse<UsuarioConRol>> {
    const response = await this.client.get<PaginatedResponse<UsuarioConRol>>('/usuarios', { params });
    return response.data;
  }

  async getUsuario(id: string): Promise<UsuarioConRol> {
    const response = await this.client.get<UsuarioConRol>(`/usuarios/${id}`);
    return response.data;
  }

  async createUsuario(data: UsuarioCreate): Promise<Usuario> {
    const response = await this.client.post<Usuario>('/usuarios', data);
    return response.data;
  }

  async updateUsuario(id: string, data: UsuarioUpdate): Promise<Usuario> {
    const response = await this.client.patch<Usuario>(`/usuarios/${id}`, data);
    return response.data;
  }

  async deleteUsuario(id: string): Promise<void> {
    await this.client.delete(`/usuarios/${id}`);
  }

  async getRoles(): Promise<Rol[]> {
    const response = await this.client.get<Rol[]>('/roles');
    return response.data;
  }

  async getModulos(): Promise<Modulo[]> {
    const response = await this.client.get<Modulo[]>('/modulos');
    return response.data;
  }

  async getModulo(id: string): Promise<Modulo> {
    const response = await this.client.get<Modulo>(`/modulos/${id}`);
    return response.data;
  }

  async createModulo(data: ModuloCreate): Promise<Modulo> {
    const response = await this.client.post<Modulo>('/modulos', data);
    return response.data;
  }

  async updateModulo(id: string, data: ModuloUpdate): Promise<Modulo> {
    const response = await this.client.patch<Modulo>(`/modulos/${id}`, data);
    return response.data;
  }

  async deleteModulo(id: string): Promise<void> {
    await this.client.delete(`/modulos/${id}`);
  }

  async getIndicadores(filters?: Filters): Promise<PaginatedResponse<IndicadorConModulo>> {
    const response = await this.client.get<PaginatedResponse<IndicadorConModulo>>('/indicadores', { params: filters });
    return response.data;
  }

  async getIndicador(id: string): Promise<IndicadorDetail> {
    const response = await this.client.get<IndicadorDetail>(`/indicadores/${id}`);
    return response.data;
  }

  async createIndicador(data: IndicadorCreate): Promise<Indicador> {
    const response = await this.client.post<Indicador>('/indicadores', data);
    return response.data;
  }

  async updateIndicador(id: string, data: IndicadorUpdate): Promise<Indicador> {
    const response = await this.client.patch<Indicador>(`/indicadores/${id}`, data);
    return response.data;
  }

  async updateValorIndicador(id: string, data: IndicadorValorUpdate): Promise<Indicador> {
    const response = await this.client.patch<Indicador>(`/indicadores/${id}/valor`, data);
    return response.data;
  }

  async deleteIndicador(id: string): Promise<void> {
    await this.client.delete(`/indicadores/${id}`);
  }

  async enviarAprobacion(id: string): Promise<AprobacionIndicador> {
    const response = await this.client.post<AprobacionIndicador>(`/indicadores/${id}/enviar-aprobacion`);
    return response.data;
  }

  async getAprobaciones(params?: { estado?: string }): Promise<AprobacionDetalle[]> {
    const response = await this.client.get<AprobacionDetalle[]>('/aprobaciones', { params });
    return response.data;
  }

  async getAprobacionesPendientes(): Promise<AprobacionDetalle[]> {
    const response = await this.client.get<AprobacionDetalle[]>('/aprobaciones/pendientes');
    return response.data;
  }

  async getAprobacion(id: string): Promise<AprobacionDetalle> {
    const response = await this.client.get<AprobacionDetalle>(`/aprobaciones/${id}`);
    return response.data;
  }

  async aprobarAprobacion(id: string, data?: AprobacionAccion): Promise<AprobacionIndicador> {
    const response = await this.client.post<AprobacionIndicador>(`/aprobaciones/${id}/aprobar`, data || {});
    return response.data;
  }

  async rechazarAprobacion(id: string, data: AprobacionAccion): Promise<AprobacionIndicador> {
    const response = await this.client.post<AprobacionIndicador>(`/aprobaciones/${id}/rechazar`, data);
    return response.data;
  }

  async getHistorico(params?: { indicador_id?: string; page?: number; page_size?: number }): Promise<PaginatedResponse<HistoricoIndicadorConUsuario>> {
    const response = await this.client.get<PaginatedResponse<HistoricoIndicadorConUsuario>>('/auditoria/historico', { params });
    return response.data;
  }

  async getHistoricoIndicador(indicadorId: string): Promise<HistoricoIndicadorConUsuario[]> {
    const response = await this.client.get<HistoricoIndicadorConUsuario[]>(`/auditoria/historico/indicador/${indicadorId}`);
    return response.data;
  }

  async getAdvertencias(): Promise<AdvertenciaConIndicador[]> {
    const response = await this.client.get<AdvertenciaConIndicador[]>('/auditoria/advertencias');
    return response.data;
  }

  async getIndicadoresPublicos(moduloId?: string): Promise<IndicadorConModulo[]> {
    const response = await this.client.get<IndicadorConModulo[]>('/public/indicadores', {
      params: moduloId ? { modulo_id: moduloId } : undefined,
    });
    return response.data;
  }

  async getModuloPublico(moduloId: string): Promise<Modulo & { indicadores: IndicadorConModulo[] }> {
    const response = await this.client.get<Modulo & { indicadores: IndicadorConModulo[] }>(`/public/modulos/${moduloId}`);
    return response.data;
  }

  async exportModuloPDF(moduloId: string): Promise<Blob> {
    const response = await this.client.get(`/export/modulos/${moduloId}/pdf`, {
      responseType: 'blob',
    });
    return response.data;
  }

  async exportModuloCSV(moduloId: string): Promise<Blob> {
    const response = await this.client.get(`/export/modulos/${moduloId}/csv`, {
      responseType: 'blob',
    });
    return response.data;
  }

  async exportIndicadorPDF(indicadorId: string): Promise<Blob> {
    const response = await this.client.get(`/export/indicadores/${indicadorId}/pdf`, {
      responseType: 'blob',
    });
    return response.data;
  }
}

export const apiClient = new ApiClient();
export default apiClient;
