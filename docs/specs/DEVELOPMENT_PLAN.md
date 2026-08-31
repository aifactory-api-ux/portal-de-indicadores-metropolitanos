# DEVELOPMENT PLAN: Portal de Indicadores Metropolitanos

## 1. ARCHITECTURE OVERVIEW

El proyecto consiste en un sistema de gestión de indicadores metropolitanos con dos componentes principales:

**Componentes:**
- **Portal Público**: Aplicación React para consulta ciudadana de indicadores, cumple WCAG 2.1 AA
- **Panel Interno**: Aplicación React para funcionarios con autenticación, carga de datos y flujo de aprobación
- **Backend API**: FastAPI con PostgreSQL para persistencia y Redis para caché
- **Infraestructura**: Docker-compose con todos los servicios

**Modelos de datos:**
- Usuario, Rol, Permiso (gestión de usuarios y RBAC)
- Modulo, Indicador (core del sistema)
- Historico_Indicador (auditoría)
- Aprobacion_Indicador (flujo de doble validación)
- Advertencia_Vigencia (alertas de datos desactualizados)

**APIs principales:**
- Autenticación JWT
- CRUD de indicadores
- Flujo de aprobación de doble validación
- Consulta de módulos e indicadores (público)
- Gestión de usuarios y roles (admin)

## 2. ACCEPTANCE CRITERIA

1. Portal público accesible sin autenticación mostrando indicadores por módulo, con fechas de actualización y advertencias de datos desactualizados (>45 días)
2. Panel interno con autenticación JWT donde funcionarios pueden crear/editar indicadores y начальть flujo de aprobación
3. Sistema de aprobación de doble validación (pendiente1 → pendiente2 → aprobado/rechazado)
4. Registro histórico de cambios con usuario, fecha, valor anterior y nuevo
5. Cumplimiento WCAG 2.1 AA en el portal público
6. Docker-compose con todos los servicios funcionando sin pasos manuales
7. Seed de datos iniciales con 5 módulos y 3-5 indicadores de ejemplo

## TEAM SCOPE (MANDATORY — PARSED BY THE PIPELINE)

**Role:** role-tl (technical_lead)

**Role:** role-be (backend_developer)

**Role:** role-fe (frontend_developer)

**Role:** role-db (database_engineer)

**Role:** role-devops (devops_support)

## 3. EXECUTABLE ITEMS

### ITEM 1: Foundation — shared types, interfaces, DB schemas, config

**Goal:** Crear toda la configuración base, tipos compartidos, modelos de datos y esquemas de base de datos que serán utilizados por todos los demás items. Incluye tipos TypeScript, modelos Python/SQLAlchemy, schemas Pydantic, tokens de diseño UI y configuración de entorno.

**Files to create:**
- backend/shared/models.py (create) - Modelos SQLAlchemy: Usuario, Rol, Permiso, RolPermiso, Modulo, Indicador, HistoricoIndicador, AprobacionIndicador, AdvertenciaVigencia con todos los enums (EstadoIndicador, EstadoAprobacion, TipoCambio, EstadoAdvertencia)
- backend/shared/schemas.py (create) - Schemas Pydantic para API: UsuarioCreate, UsuarioUpdate, UsuarioResponse, RolCreate, ModuloCreate, IndicadorCreate, IndicadorUpdate, HistoricoResponse, etc.
- backend/shared/config.py (create) - Configuración con pydantic-settings: DatabaseSettings, JWTSettings, RedisSettings, AppSettings
- backend/shared/database.py (create) - Conexión SQLAlchemy con create_all(), get_db(), y función de seed
- frontend/src/shared/types.ts (create) - Interfaces TypeScript: Usuario, Rol, Modulo, Indicador, Historico, Aprobacion, Advertencia, estados.enums
- frontend/src/shared/config.ts (create) - Configuración de entorno: VITE_API_URL, constants de la app
- frontend/src/shared/api.ts (create) - Cliente Axios configurado con interceptors para auth
- frontend/src/styles/tokens.ts (create) - Design tokens verbatim: colors, typography, spacing, radii, shadows, motion
- backend/db/schema.sql (create) - Schema PostgreSQL completo con tablas, foreign keys, indexes, y seed de 5 módulos + indicadores ejemplo
- backend/alembic.ini (create) - Configuración Alembic para migraciones
- backend/alembic/env.py (create) - Environment Alembic con import de models
- backend/alembic/versions/001_initial.py (create) - Migración inicial con todas las tablas

**Dependencies:** None

**Validation:** 
- Python: `python -c "from backend.shared.models import *; from backend.shared.schemas import *; from backend.shared.config import *; print('OK')"`
- TypeScript: `cd frontend && npx tsc --noEmit src/shared/types.ts src/shared/config.ts src/styles/tokens.ts`

**Role:** role-tl (technical_lead)

### ITEM 2: Backend — Core API (auth, usuarios, roles, módulos)

**Goal:** Implementar la API core del backend: autenticación JWT, CRUD de usuarios/roles/permisos, gestión de módulos. Incluir endpoints de login, registro, verificación de tokens y creación/edición/eliminación de usuarios con roles.

**Files to create:**
- backend/src/main.py (create) - FastAPI app con lifespan, CORS, health endpoint, registro de routers
- backend/src/auth/jwt.py (create) - JWT handler: create_access_token, decode_token, TokenData
- backend/src/auth/password.py (create) - Hashing con passlib: hash_password, verify_password
- backend/src/auth/deps.py (create) - Dependencies: get_current_user, require_role, require_permission
- backend/src/routers/auth.py (create) - POST /auth/login, POST /auth/register, POST /auth/refresh
- backend/src/routers/usuarios.py (create) - CRUD /usuarios: GET, POST, PUT, DELETE
- backend/src/routers/roles.py (create) - CRUD /roles: GET, POST, PUT, DELETE
- backend/src/routers/modulos.py (create) - CRUD /modulos: GET, POST, PUT, DELETE
- backend/src/services/usuario_service.py (create) - Lógica de negocio para usuarios
- backend/src/services/rol_service.py (create) - Lógica de negocio para roles
- backend/Dockerfile (create) - Multi-stage build: python:3.11-slim, poetry, CMD uvicorn src.main:app

**Dependencies:** Item 1

**Validation:** 
- Health check: `curl http://localhost:8000/health`
- Auth test: `curl -X POST http://localhost:8000/auth/login -H "Content-Type: application/json" -d '{"email":"admin@test.com","password":"admin123"}'`

**Role:** role-be (backend_developer)

### ITEM 3: Backend — Indicadores y Flujo de Aprobación

**Goal:** Implementar API completa de indicadores: CRUD, histórico de cambios, flujo de aprobación de doble validación, advertencias de vigencia. Incluir endpoints públicos y privados.

**Files to create:**
- backend/src/routers/indicadores.py (create) - CRUD /indicadores: GET (público y admin), POST, PUT, DELETE + /indicadores/{id}/historico
- backend/src/routers/aprobaciones.py (create) - Flujo /indicadores/{id}/aprobar: POST solicitud, POST aprobar1, POST aprobar2, POST rechazar
- backend/src/routers/publico.py (create) - Endpoints públicos: GET /publico/modulos, GET /publico/indicadores, GET /publico/indicadores/{id}
- backend/src/services/indicador_service.py (create) - Lógica: create, update, cambiar_estado, validar_vigencia
- backend/src/services/aprobacion_service.py (create) - Lógica: solicitar_aprobacion, aprobar, rechazar, verificar_estado
- backend/src/services/historico_service.py (create) - Lógica: registrar_cambio, obtener_historico
- backend/src/services/advertencia_service.py (create) - Lógica: verificar_vigencia, crear_advertencia, resolver_advertencia
- backend/src/models/database.py (create) - Archivo de modelos SQLAlchemy (importa de shared)
- backend/src/models/schemas.py (create) - Schemas Pydantic locales (importa de shared, añade validación)

**Dependencies:** Item 1, Item 2

**Validation:**
- GET /publico/modulos debe retornar 5 módulos
- POST /indicadores crea indicador en estado "borrador"
- Flujo aprobación: borrador → pendiente_aprobacion → aprobado

**Role:** role-be (backend_developer)

### ITEM 4: Frontend — Design System y Componentes Base UI

**Goal:** Implementar el Design System completo según contrato UI/UX: tokens de diseño, componentes base reutilizables (Button, Card, Input, Table, Modal, Alert, Pagination, Header, Footer). Todos cumplen con WCAG 2.1 AA.

**Files to create:**
- frontend/src/styles/global.css (create) - Estilos globales, reset CSS, variables CSS derivadas de tokens
- frontend/src/components/ui/Button.tsx (create) - Componente Button: variants (primary, secondary, danger), sizes, estados hover/focus/disabled
- frontend/src/components/ui/Card.tsx (create) - Componente Card: título, contenido, pie, variants
- frontend/src/components/ui/Input.tsx (create) - Componente Input: label, error, helper text, tipos (text, number, date)
- frontend/src/components/ui/Select.tsx (create) - Componente Select: opciones, selected, onChange
- frontend/src/components/ui/Table.tsx (create) - Componente Table: headers, rows, pagination
- frontend/src/components/ui/Modal.tsx (create) - Componente Modal: title, children, actions, open, onClose
- frontend/src/components/ui/Alert.tsx (create) - Componente Alert: types (success, error, warning, info)
- frontend/src/components/ui/Pagination.tsx (create) - Componente Pagination: page, total, onPageChange
- frontend/src/components/ui/Header.tsx (create) - Componente Header: logo, nav links, user menu, accessibility
- frontend/src/components/ui/Footer.tsx (create) - Componente Footer: institucional info, links, accesibilidad
- frontend/src/components/ui/Badge.tsx (create) - Componente Badge: estados (borrador, pendiente, aprobado, rechazado)
- frontend/src/components/ui/Chart.tsx (create) - Componentes de gráfico: BarChart, LineChart con Recharts
- frontend/src/components/ui/Spinner.tsx (create) - Componente Spinner/Loader

**Dependencies:** Item 1

**Validation:**
- `npm run build` compila sin errores
- Componentes renderizan correctamente con props

**Role:** role-fe (frontend_developer)

### ITEM 5: Frontend — Portal Público (Home y Módulos)

**Goal:** Implementar las páginas públicas del portal: Home (lista de módulos) y Módulo de Indicadores (lista de indicadores por módulo con filtros). Público sin autenticación.

**Files to create:**
- frontend/src/pages/publico/Home.tsx (create) - Página Home: hero, resumen, cards de 5 módulos, footer
- frontend/src/pages/publico/Modulo.tsx (create) - Página Módulo: breadcrumbs, hero, filtros (período, búsqueda), lista de indicadores
- frontend/src/pages/publico/IndicadorDetalle.tsx (create) - Página Detalle: breadcrumbs, datos clave, gráfico histórico, nota de transparencia
- frontend/src/components/publico/IndicadorCard.tsx (create) - Card de indicador: valor, unidad, fecha, semáforo, advertencia
- frontend/src/components/publico/ModuloCard.tsx (create) - Card de módulo: nombre, descripción, cantidad indicadores
- frontend/src/components/publico/Filtros.tsx (create) - Componente de filtros: selector período, búsqueda
- frontend/src/components/publico/Breadcrumbs.tsx (create) - Breadcrumbs: navegación jerárquica
- frontend/src/context/PublicoContext.tsx (create) - Context para datos públicos: módulos, indicadores
- frontend/src/App.publico.tsx (create) - Router y layout paraPortal Público

**Dependencies:** Item 1, Item 4

**Validation:**
- Home muestra los 5 módulos del seed
- Módulo muestra indicadores filtrables
- Detalle muestra histórico y gráfico

**Role:** role-fe (frontend_developer)

### ITEM 6: Frontend — Panel Interno (Auth, Dashboard, Gestión)

**Goal:** Implementar el panel interno con autenticación: login, dashboard, gestión de indicadores (CRUD), flujo de aprobación. Requiere JWT auth.

**Files to create:**
- frontend/src/pages/auth/Login.tsx (create) - Página Login: email, password, recordar, botón submit
- frontend/src/pages/auth/Callback.tsx (create) - Callback OAuth si aplica
- frontend/src/pages/admin/Dashboard.tsx (create) - Dashboard: stats, indicadores pendientes, advertencias
- frontend/src/pages/admin/IndicadoresList.tsx (create) - Lista indicadores: filtros, tabla, paginación, acciones
- frontend/src/pages/admin/IndicadorForm.tsx (create) - Formulario crear/editar indicador
- frontend/src/pages/admin/Aprobaciones.tsx (create) - Lista aprobaciones pendientes, acciones aprobar/rechazar
- frontend/src/pages/admin/Usuarios.tsx (create) - Gestión usuarios: tabla, crear, editar, roles
- frontend/src/pages/admin/Historico.tsx (create) - Ver histórico de cambios por indicador
- frontend/src/components/admin/IndicadorTable.tsx (create) - Tabla con acciones: editar, eliminar, solicitar aprobación
- frontend/src/components/admin/AprobacionModal.tsx (create) - Modal para aprobar/rechazar con comentarios
- frontend/src/context/AuthContext.tsx (create) - Context auth: login, logout, user, token, roles
- frontend/src/App.admin.tsx (create) - Router y layout para Panel Interno (con auth guard)
- frontend/src/components/layout/AdminLayout.tsx (create) - Layout: sidebar, header, contenido

**Dependencies:** Item 1, Item 4, Item 5

**Validation:**
- Login con credenciales retorna JWT
- Dashboard muestra indicadores pendientes
- CRUD de indicadores funcional

**Role:** role-fe (frontend_developer)

### ITEM 7: Frontend — Configuración y Exports

**Goal:** Configuración final del frontend: main.tsx entry, App principal con routing, vite config, environment, Dockerfile multi-stage nginx.

**Files to create:**
- frontend/src/main.tsx (create) - Entry point: ReactDOM.createRoot, Provider setup
- frontend/src/App.tsx (create) - Router principal: rutas público y admin, redirect según path
- frontend/src/vite-env.d.ts (create) - Vite env types: VITE_API_URL
- frontend/vite.config.ts (create) - Vite config: proxy, aliases, plugins
- frontend/index.html (create) - HTML template con meta tags accesibilidad
- frontend/Dockerfile (create) - Multi-stage: node:20-alpine build, nginx:alpine serve, EXPOSE 80
- frontend/tsconfig.json (create) - TypeScript config: strict, paths aliases
- frontend/.eslintrc.json (create) - ESLint config React
- frontend/src/hooks/useIndicadores.ts (create) - Hook: fetch indicadores con caching
- frontend/src/hooks/useAuth.ts (create) - Hook: auth state y methods
- frontend/src/hooks/useAprobacion.ts (create) - Hook: flujo aprobación

**Dependencies:** Item 1, Item 4, Item 5, Item 6

**Validation:**
- `npm run build` genera dist/
- Dockerfile construye imagen

**Role:** role-fe (frontend_developer)

### ITEM 8: Infrastructure & Deployment

**Goal:** Configuración completa de infraestructura: docker-compose con todos los servicios (backend, frontend, postgres, redis, nginx), scripts de setup, documentación. Ejecución zero-manual-steps.

**Files to create:**
- docker-compose.yml (create) - Servicios: backend (8000), frontend (80), postgres (5432), redis (6379), nginx (8080), healthchecks
- .env.example (create) - Variables: DATABASE_URL, JWT_SECRET, REDIS_URL, VITE_API_URL, etc.
- .gitignore (create) - node_modules, dist, .env, __pycache__, *.pyc, .venv
- .dockerignore (create) - node_modules, .git, *.log, dist, .env
- run.sh (create) - Script: valida Docker, build, up, wait healthy, imprime URL
- README.md (create) - Docs: Prerequisites, Clone, Run, Test, Endpoints, Architecture
- nginx/nginx.conf (create) - Config nginx: reverse proxy, static files, gzip, headers
- docs/architecture.md (create) - Diagrama arquitectura, componentes, flujo datos

**Dependencies:** All previous items

**Validation:**
- `./run.sh` ejecuta sin errores
- `curl http://localhost/health` retorna OK
- Portal accesible en http://localhost

**Role:** role-devops (devops_support)