# Delivery Report

**Outcome:** `partial`

## Completion metrics

- Implementation files: 13
- Expected implementation files: 87
- Blocking items: 1/15 done
- Failed items: 1
- Requirements: 0/0 met
- Fidelity: 0.0%
- Abort reason: Retry budget exceeded for 2

## Outstanding findings

- SPEC §6 import contract cannot resolve local module `backend.api.routes`. Create the module at `backend/api/routes.py` or correct the SPEC/import path to the approved implementation file.
- SPEC §6 import contract cannot resolve local module `backend.models.database`. Create the module at `backend/models/database.py` or correct the SPEC/import path to the approved implementation file.
- SPEC §6 import contract cannot resolve local module `backend.config`. Create the module at `backend/config.py` or correct the SPEC/import path to the approved implementation file.
- SPEC §6 import contract cannot resolve local module `backend.core.security`. Create the module at `backend/core/security.py` or correct the SPEC/import path to the approved implementation file.
- SPEC §6 import contract cannot resolve local module `backend.models.schemas`. Create the module at `backend/models/schemas.py` or correct the SPEC/import path to the approved implementation file.
- Contract defines GET /api/v1/aprobaciones but no matching backend route found
- Contract defines GET /api/v1/aprobaciones/pendientes but no matching backend route found
- Contract defines GET /api/v1/aprobaciones/{aprobacion_id} but no matching backend route found
- Contract defines POST /api/v1/aprobaciones/{aprobacion_id}/aprobar but no matching backend route found
- Contract defines POST /api/v1/aprobaciones/{aprobacion_id}/rechazar but no matching backend route found
- Contract defines GET /api/v1/auditoria/advertencias but no matching backend route found
- Contract defines GET /api/v1/auditoria/historico but no matching backend route found
- Contract defines GET /api/v1/auditoria/historico/indicador/{indicador_id} but no matching backend route found
- Contract defines POST /api/v1/auth/login but no matching backend route found
- Contract defines POST /api/v1/auth/logout but no matching backend route found
- Contract defines GET /api/v1/auth/me but no matching backend route found
- Contract defines POST /api/v1/auth/refresh but no matching backend route found
- Contract defines GET /api/v1/indicadores but no matching backend route found
- Contract defines POST /api/v1/indicadores but no matching backend route found
- Contract defines DELETE /api/v1/indicadores/{indicador_id} but no matching backend route found
- Contract defines GET /api/v1/indicadores/{indicador_id} but no matching backend route found
- Contract defines PUT /api/v1/indicadores/{indicador_id} but no matching backend route found
- Contract defines POST /api/v1/indicadores/{indicador_id}/advertencias but no matching backend route found
- Contract defines POST /api/v1/indicadores/{indicador_id}/enviar-aprobacion but no matching backend route found
- Contract defines GET /api/v1/indicadores/{indicador_id}/historico but no matching backend route found
- Contract defines PATCH /api/v1/indicadores/{indicador_id}/valor but no matching backend route found
- Contract defines GET /api/v1/modulos but no matching backend route found
- Contract defines POST /api/v1/modulos but no matching backend route found
- Contract defines DELETE /api/v1/modulos/{modulo_id} but no matching backend route found
- Contract defines GET /api/v1/modulos/{modulo_id} but no matching backend route found
- Contract defines PUT /api/v1/modulos/{modulo_id} but no matching backend route found
- Contract defines GET /api/v1/permisos but no matching backend route found
- Contract defines POST /api/v1/permisos but no matching backend route found
- Contract defines GET /api/v1/public/export/indicador/{indicador_id}/pdf but no matching backend route found
- Contract defines GET /api/v1/public/export/modulo/{modulo_id}/csv but no matching backend route found
- Contract defines GET /api/v1/public/export/modulo/{modulo_id}/pdf but no matching backend route found
- Contract defines GET /api/v1/public/indicadores/{indicador_id} but no matching backend route found
- Contract defines GET /api/v1/public/indicadores/{indicador_id}/historico but no matching backend route found
- Contract defines GET /api/v1/public/modulos but no matching backend route found
- Contract defines GET /api/v1/public/modulos/{modulo_id}/indicadores but no matching backend route found
- Contract defines GET /api/v1/reportes/indicador/{indicador_id} but no matching backend route found
- Contract defines GET /api/v1/reportes/indicadores but no matching backend route found
- Contract defines GET /api/v1/reportes/modulo/{modulo_id} but no matching backend route found
- Contract defines GET /api/v1/roles but no matching backend route found
- Contract defines POST /api/v1/roles but no matching backend route found
- Contract defines DELETE /api/v1/roles/{rol_id} but no matching backend route found
- Contract defines GET /api/v1/roles/{rol_id}/permisos but no matching backend route found
- Contract defines PUT /api/v1/roles/{rol_id}/permisos but no matching backend route found
- Contract defines GET /api/v1/usuarios but no matching backend route found
- Contract defines POST /api/v1/usuarios but no matching backend route found
- Contract defines DELETE /api/v1/usuarios/{usuario_id} but no matching backend route found
- Contract defines GET /api/v1/usuarios/{usuario_id} but no matching backend route found
- Contract defines PUT /api/v1/usuarios/{usuario_id} but no matching backend route found
- Contract defines PATCH /api/v1/usuarios/{usuario_id}/password but no matching backend route found
- Functional requirement not implemented: **Portal Público de Consulta (acceso libre)**
Implementation approach: Public API endpoints without authentication; PublicLayout with Header/Footer
Missing file(s) that must be created/completed:
  - `backend/api/routes/public.py`
  - `frontend/src/pages/public/`
  - `frontend/src/components/layout/PublicLayout.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Módulos de indicadores (5 módulos)**
Implementation approach: Modulo model and CRUD; display as cards on home page
Missing file(s) that must be created/completed:
  - `backend/models/database.py:Modulo`
  - `backend/api/routes/modulos.py`
  - `frontend/src/pages/public/Home.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Indicadores por módulo**
Implementation approach: indicador_id → modulo_id relationship; filtered list endpoint
Missing file(s) that must be created/completed:
  - `backend/api/routes/public.py:get_modulo_indicadores`
  - `frontend/src/pages/public/ModuloDetail.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Detalle de indicador con gráfico**
Implementation approach: Individual indicator page with Recharts visualization
Missing file(s) that must be created/completed:
  - `frontend/src/pages/public/IndicadorDetail.tsx`
  - `frontend/src/components/ui/BarChart.tsx`
  - `frontend/src/components/ui/LineChart.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Fecha de última actualización**
Implementation approach: fecha_ultima_actualizacion field on Indicador; displayed on all views
Missing file(s) that must be created/completed:
  - `backend/models/database.py:Indicador`
  - `frontend/src/components/ui/Card.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Advertencia dato desactualizado (>45 días)**
Implementation approach: VigenciaService checks days since update; Advertencia_Vigencia table
Missing file(s) that must be created/completed:
  - `backend/api/services/vigencia_service.py`
  - `frontend/src/components/ui/Alert.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Semáforo de estado (verde/amarillo/rojo)**
Implementation approach: StatusBadge component with EstadoIndicador mapping
Missing file(s) that must be created/completed:
  - `frontend/src/components/ui/StatusBadge.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Exportar módulo a PDF**
Implementation approach: ExportService generates PDF via reportlab/jinja2
Missing file(s) that must be created/completed:
  - `backend/api/services/export_service.py`
  - `backend/api/routes/reportes.py`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Exportar módulo a CSV**
Implementation approach: CSV generation from indicator data
Missing file(s) that must be created/completed:
  - `backend/api/services/export_service.py`
  - `backend/api/routes/public.py`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Panel Interno de Gestión (login requerido)**
Implementation approach: Protected routes with JWT authentication; AdminLayout
Missing file(s) that must be created/completed:
  - `backend/api/routes/auth.py`
  - `frontend/src/pages/auth/Login.tsx`
  - `frontend/src/components/layout/AdminLayout.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Carga de datos de indicador**
Implementation approach: IndicadorValorUpdate PATCH endpoint; form in admin panel
Missing file(s) that must be created/completed:
  - `backend/api/routes/indicadores.py:update_valor`
  - `frontend/src/pages/admin/IndicadorForm.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Envío para revisión**
Implementation approach: Submit to approval workflow endpoint
Missing file(s) that must be created/completed:
  - `backend/api/routes/indicadores.py:enviar_aprobacion`
  - `frontend/src/hooks/useIndicadoresAdmin.ts`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Flujo de aprobación (doble validación)**
Implementation approach: Aprobacion_Indicador model with two approval stages
Missing file(s) that must be created/completed:
  - `backend/api/services/aprobacion_service.py`
  - `backend/api/routes/aprobaciones.py`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Aprobador 1 y Aprobador 2**
Implementation approach: usuario_id_aprobador1/aprobador2 fields; estado progression
Missing file(s) that must be created/completed:
  - `backend/models/database.py:Aprobacion_Indicador`
  - `frontend/src/pages/admin/AprobacionesList.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Rechazo con comentarios**
Implementation approach: Required comentarios on reject action
Missing file(s) that must be created/completed:
  - `backend/api/routes/aprobaciones.py:rechazar`
  - `frontend/src/components/ui/Modal.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Sistema de autenticación propio**
Implementation approach: JWT-based auth with password hashing
Missing file(s) that must be created/completed:
  - `backend/core/security.py`
  - `backend/api/routes/auth.py`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Roles: Funcionario, Aprobador, Admin, Comunicaciones**
Implementation approach: Rol model with enum; RBAC middleware
Missing file(s) that must be created/completed:
  - `backend/models/database.py:Rol`
  - `backend/core/permissions.py`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Permisos: cargar_indicador, aprobar_indicador, etc.**
Implementation approach: Permiso model and Rol_Permiso many-to-many
Missing file(s) that must be created/completed:
  - `backend/models/database.py:Permiso`
  - `backend/models/database.py:RolPermiso`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Gestión de usuarios y permisos (Admin)**
Implementation approach: Full CRUD for users, roles, permissions
Missing file(s) that must be created/completed:
  - `backend/api/routes/usuarios.py`
  - `backend/api/routes/roles.py`
  - `frontend/src/pages/admin/UsuariosList.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Registro de auditoría (histórico)**
Implementation approach: Historico_Indicador records all changes with usuario_id_cambio
Missing file(s) that must be created/completed:
  - `backend/models/database.py:Historico_Indicador`
  - `backend/api/routes/auditoria.py`
  - `frontend/src/pages/admin/AuditoriaList.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **WCAG 2.1 AA accesibilidad**
Implementation approach: Semantic HTML, focus states, contrast ratios via tokens
Missing file(s) that must be created/completed:
  - `All `frontend/src/components/ui/*.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Diseño institucional (azul #003DA5)**
Implementation approach: tokens.colors.primary_blue used everywhere
Missing file(s) that must be created/completed:
  - `All components import from `tokens.ts`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Tipografía Inter, mínimo 16px**
Implementation approach: tokens.typography applied globally
Missing file(s) that must be created/completed:
  - `frontend/src/styles/global.css`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Responsive design (mobile/tablet/desktop)**
Implementation approach: CSS Grid/Flex with breakpoints; mobile-first approach
Missing file(s) that must be created/completed:
  - `frontend/src/styles/global.css`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Navegación principal (Header)**
Implementation approach: Header component with logo, nav links, user menu
Missing file(s) that must be created/completed:
  - `frontend/src/components/ui/Header.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Breadcrumbs (migas de pan)**
Implementation approach: Breadcrumbs component on inner pages
Missing file(s) that must be created/completed:
  - `frontend/src/components/ui/Breadcrumbs.tsx`
  - `frontend/src/pages/public/ModuloDetail.tsx`
  - `frontend/src/pages/public/IndicadorDetail.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Tabla de datos con paginación**
Implementation approach: DataTable component with pagination props
Missing file(s) that must be created/completed:
  - `frontend/src/components/ui/DataTable.tsx`
  - `frontend/src/pages/admin/IndicadoresList.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Formularios con validación**
Implementation approach: React Hook Form with error display
Missing file(s) that must be created/completed:
  - `frontend/src/pages/admin/IndicadorForm.tsx`
  - `frontend/src/components/ui/Input.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Alertas y mensajes**
Implementation approach: Alert component with success/error/warning variants
Missing file(s) that must be created/completed:
  - `frontend/src/components/ui/Alert.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Modal para confirmaciones**
Implementation approach: Modal component for approve/reject dialogs
Missing file(s) that must be created/completed:
  - `frontend/src/components/ui/Modal.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Footer institucional**
Implementation approach: Footer component with institution info and links
Missing file(s) that must be created/completed:
  - `frontend/src/components/ui/Footer.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Docker containerization**
Implementation approach: Dockerfile for backend and frontend; docker-compose
Missing file(s) that must be created/completed:
  - `backend/Dockerfile`
  - `frontend/Dockerfile`
  - `docker-compose.yml`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **PostgreSQL persistencia**
Implementation approach: SQLAlchemy with PostgreSQL dialect
Missing file(s) that must be created/completed:
  - `backend/models/database.py`
  - `backend/config.py`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Redis cache (opcional)**
Implementation approach: Redis integration for session/token caching
Missing file(s) that must be created/completed:
  - `backend/config.py`
  - `backend/core/security.py`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Functional requirement not implemented: **Conexión a Nube Gubernamental Autorizada**
Implementation approach: Deployment configuration in docker-compose
Missing file(s) that must be created/completed:
  - `docker-compose.yml`
  - `nginx.conf`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- Fidelity verifier unavailable: Fidelity verifier unavailable: fidelity response does not contain assessments[]
- Ítem no completado: Foundation — shared types, interfaces, DB schemas, config (2/2)
- Ítem no completado: Backend — Core API (auth, usuarios, roles, módulos) (2/2)
- Ítem no completado: Backend — Indicadores y Flujo de Aprobación (1/2)
- Ítem no completado: Backend — Indicadores y Flujo de Aprobación (2/2)
- Ítem no completado: Frontend — Design System y Componentes Base UI (1/2)
- Ítem no completado: Frontend — Design System y Componentes Base UI (2/2)
- Ítem no completado: Frontend — Portal Público (Home y Módulos) (1/2)
- Ítem no completado: Frontend — Portal Público (Home y Módulos) (2/2)
- Ítem no completado: Frontend — Panel Interno (Auth, Dashboard, Gestión) (1/2)
- Ítem no completado: Frontend — Panel Interno (Auth, Dashboard, Gestión) (2/2)
- Ítem no completado: Frontend — Configuración y Exports (1/2)
- Ítem no completado: Frontend — Configuración y Exports (2/2)
- Ítem no completado: Infrastructure & Deployment
- [project] SPEC §6 import contract cannot resolve local module `backend.api.routes`. Create the module at `backend/api/routes.py` or correct the SPEC/import path to the approved implementation file.
- [project] SPEC §6 import contract cannot resolve local module `backend.models.database`. Create the module at `backend/models/database.py` or correct the SPEC/import path to the approved implementation file.
- [project] SPEC §6 import contract cannot resolve local module `backend.config`. Create the module at `backend/config.py` or correct the SPEC/import path to the approved implementation file.
- [project] SPEC §6 import contract cannot resolve local module `backend.core.security`. Create the module at `backend/core/security.py` or correct the SPEC/import path to the approved implementation file.
- [project] SPEC §6 import contract cannot resolve local module `backend.models.schemas`. Create the module at `backend/models/schemas.py` or correct the SPEC/import path to the approved implementation file.
- [project] Functional requirement not implemented: **Portal Público de Consulta (acceso libre)**
Implementation approach: Public API endpoints without authentication; PublicLayout with Header/Footer
Missing file(s) that must be created/completed:
  - `backend/api/routes/public.py`
  - `frontend/src/pages/public/`
  - `frontend/src/components/layout/PublicLayout.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Módulos de indicadores (5 módulos)**
Implementation approach: Modulo model and CRUD; display as cards on home page
Missing file(s) that must be created/completed:
  - `backend/models/database.py:Modulo`
  - `backend/api/routes/modulos.py`
  - `frontend/src/pages/public/Home.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Indicadores por módulo**
Implementation approach: indicador_id → modulo_id relationship; filtered list endpoint
Missing file(s) that must be created/completed:
  - `backend/api/routes/public.py:get_modulo_indicadores`
  - `frontend/src/pages/public/ModuloDetail.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Detalle de indicador con gráfico**
Implementation approach: Individual indicator page with Recharts visualization
Missing file(s) that must be created/completed:
  - `frontend/src/pages/public/IndicadorDetail.tsx`
  - `frontend/src/components/ui/BarChart.tsx`
  - `frontend/src/components/ui/LineChart.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Fecha de última actualización**
Implementation approach: fecha_ultima_actualizacion field on Indicador; displayed on all views
Missing file(s) that must be created/completed:
  - `backend/models/database.py:Indicador`
  - `frontend/src/components/ui/Card.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Advertencia dato desactualizado (>45 días)**
Implementation approach: VigenciaService checks days since update; Advertencia_Vigencia table
Missing file(s) that must be created/completed:
  - `backend/api/services/vigencia_service.py`
  - `frontend/src/components/ui/Alert.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Semáforo de estado (verde/amarillo/rojo)**
Implementation approach: StatusBadge component with EstadoIndicador mapping
Missing file(s) that must be created/completed:
  - `frontend/src/components/ui/StatusBadge.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Exportar módulo a PDF**
Implementation approach: ExportService generates PDF via reportlab/jinja2
Missing file(s) that must be created/completed:
  - `backend/api/services/export_service.py`
  - `backend/api/routes/reportes.py`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Exportar módulo a CSV**
Implementation approach: CSV generation from indicator data
Missing file(s) that must be created/completed:
  - `backend/api/services/export_service.py`
  - `backend/api/routes/public.py`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Panel Interno de Gestión (login requerido)**
Implementation approach: Protected routes with JWT authentication; AdminLayout
Missing file(s) that must be created/completed:
  - `backend/api/routes/auth.py`
  - `frontend/src/pages/auth/Login.tsx`
  - `frontend/src/components/layout/AdminLayout.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Carga de datos de indicador**
Implementation approach: IndicadorValorUpdate PATCH endpoint; form in admin panel
Missing file(s) that must be created/completed:
  - `backend/api/routes/indicadores.py:update_valor`
  - `frontend/src/pages/admin/IndicadorForm.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Envío para revisión**
Implementation approach: Submit to approval workflow endpoint
Missing file(s) that must be created/completed:
  - `backend/api/routes/indicadores.py:enviar_aprobacion`
  - `frontend/src/hooks/useIndicadoresAdmin.ts`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Flujo de aprobación (doble validación)**
Implementation approach: Aprobacion_Indicador model with two approval stages
Missing file(s) that must be created/completed:
  - `backend/api/services/aprobacion_service.py`
  - `backend/api/routes/aprobaciones.py`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Aprobador 1 y Aprobador 2**
Implementation approach: usuario_id_aprobador1/aprobador2 fields; estado progression
Missing file(s) that must be created/completed:
  - `backend/models/database.py:Aprobacion_Indicador`
  - `frontend/src/pages/admin/AprobacionesList.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Rechazo con comentarios**
Implementation approach: Required comentarios on reject action
Missing file(s) that must be created/completed:
  - `backend/api/routes/aprobaciones.py:rechazar`
  - `frontend/src/components/ui/Modal.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Sistema de autenticación propio**
Implementation approach: JWT-based auth with password hashing
Missing file(s) that must be created/completed:
  - `backend/core/security.py`
  - `backend/api/routes/auth.py`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Roles: Funcionario, Aprobador, Admin, Comunicaciones**
Implementation approach: Rol model with enum; RBAC middleware
Missing file(s) that must be created/completed:
  - `backend/models/database.py:Rol`
  - `backend/core/permissions.py`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Permisos: cargar_indicador, aprobar_indicador, etc.**
Implementation approach: Permiso model and Rol_Permiso many-to-many
Missing file(s) that must be created/completed:
  - `backend/models/database.py:Permiso`
  - `backend/models/database.py:RolPermiso`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Gestión de usuarios y permisos (Admin)**
Implementation approach: Full CRUD for users, roles, permissions
Missing file(s) that must be created/completed:
  - `backend/api/routes/usuarios.py`
  - `backend/api/routes/roles.py`
  - `frontend/src/pages/admin/UsuariosList.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Registro de auditoría (histórico)**
Implementation approach: Historico_Indicador records all changes with usuario_id_cambio
Missing file(s) that must be created/completed:
  - `backend/models/database.py:Historico_Indicador`
  - `backend/api/routes/auditoria.py`
  - `frontend/src/pages/admin/AuditoriaList.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **WCAG 2.1 AA accesibilidad**
Implementation approach: Semantic HTML, focus states, contrast ratios via tokens
Missing file(s) that must be created/completed:
  - `All `frontend/src/components/ui/*.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Diseño institucional (azul #003DA5)**
Implementation approach: tokens.colors.primary_blue used everywhere
Missing file(s) that must be created/completed:
  - `All components import from `tokens.ts`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Tipografía Inter, mínimo 16px**
Implementation approach: tokens.typography applied globally
Missing file(s) that must be created/completed:
  - `frontend/src/styles/global.css`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Responsive design (mobile/tablet/desktop)**
Implementation approach: CSS Grid/Flex with breakpoints; mobile-first approach
Missing file(s) that must be created/completed:
  - `frontend/src/styles/global.css`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Navegación principal (Header)**
Implementation approach: Header component with logo, nav links, user menu
Missing file(s) that must be created/completed:
  - `frontend/src/components/ui/Header.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Breadcrumbs (migas de pan)**
Implementation approach: Breadcrumbs component on inner pages
Missing file(s) that must be created/completed:
  - `frontend/src/components/ui/Breadcrumbs.tsx`
  - `frontend/src/pages/public/ModuloDetail.tsx`
  - `frontend/src/pages/public/IndicadorDetail.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Tabla de datos con paginación**
Implementation approach: DataTable component with pagination props
Missing file(s) that must be created/completed:
  - `frontend/src/components/ui/DataTable.tsx`
  - `frontend/src/pages/admin/IndicadoresList.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Formularios con validación**
Implementation approach: React Hook Form with error display
Missing file(s) that must be created/completed:
  - `frontend/src/pages/admin/IndicadorForm.tsx`
  - `frontend/src/components/ui/Input.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Alertas y mensajes**
Implementation approach: Alert component with success/error/warning variants
Missing file(s) that must be created/completed:
  - `frontend/src/components/ui/Alert.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Modal para confirmaciones**
Implementation approach: Modal component for approve/reject dialogs
Missing file(s) that must be created/completed:
  - `frontend/src/components/ui/Modal.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Footer institucional**
Implementation approach: Footer component with institution info and links
Missing file(s) that must be created/completed:
  - `frontend/src/components/ui/Footer.tsx`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Docker containerization**
Implementation approach: Dockerfile for backend and frontend; docker-compose
Missing file(s) that must be created/completed:
  - `backend/Dockerfile`
  - `frontend/Dockerfile`
  - `docker-compose.yml`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **PostgreSQL persistencia**
Implementation approach: SQLAlchemy with PostgreSQL dialect
Missing file(s) that must be created/completed:
  - `backend/models/database.py`
  - `backend/config.py`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Redis cache (opcional)**
Implementation approach: Redis integration for session/token caching
Missing file(s) that must be created/completed:
  - `backend/config.py`
  - `backend/core/security.py`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
- [project] Functional requirement not implemented: **Conexión a Nube Gubernamental Autorizada**
Implementation approach: Deployment configuration in docker-compose
Missing file(s) that must be created/completed:
  - `docker-compose.yml`
  - `nginx.conf`

Instructions:
1. Create each missing file with complete, production-ready implementation.
2. Wire it into the service that owns it (add imports, register routes, etc.).
3. Do NOT create stub or placeholder files — implement the full logic.
4. Verify the file exists on disk after writing.
