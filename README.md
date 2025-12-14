# OCR Enterprise SaaS

## Descripción General

OCR Enterprise SaaS es un sistema empresarial para procesamiento automatizado de documentos mediante OCR (Reconocimiento Óptico de Caracteres) integrado con Odoo Community como ERP central.

**Problema empresarial que resuelve:** Automatización del procesamiento de facturas, contratos y documentos comerciales mediante IA, integrando los datos extraídos directamente en el flujo de trabajo empresarial de Odoo.

**Arquitectura clave:**
- **FastAPI** como IA Gateway para procesamiento OCR
- **Odoo Community** como ERP central para gestión empresarial
- **PostgreSQL** como base de datos compartida pero segregada

## Filosofía de Construcción

Este proyecto sigue un enfoque incremental y profesional basado en:

1. **Infraestructura primero**: Configuración sólida de Docker, redes y variables antes de lógica de negocio
2. **Separación clara**: Backend, frontend y ERP como servicios independientes pero integrados
3. **Buenas prácticas**: Inspirado en Odoo Development Cookbook y arquitecturas enterprise modernas
4. **Preparado para escalar**: Estructura diseñada para crecer desde desarrollo a producción

## Arquitectura General

La arquitectura sigue un patrón de microservicios desacoplados:

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   PostgreSQL    │    │   FastAPI       │    │   Odoo          │
│   (Postgres 15) │◄──►│   (IA Gateway)  │◄──►│   Community     │
│                 │    │                 │    │   (ERP)         │
└─────────────────┘    └─────────────────┘    └─────────────────┘
        │                       │                       │
        └───────────────────────┴───────────────────────┘
                            │
                    ┌───────────────┐
                    │ Docker Compose│
                    │   (Orquest.)  │
                    └───────────────┘
```

- **PostgreSQL**: Base de datos compartida con dos bases de datos separadas (Odoo y Backend)
- **FastAPI**: Gateway de IA que procesa documentos y se comunica con Odoo vía API
- **Odoo Community**: ERP central donde se integran los datos extraídos
- **Docker Compose**: Orquestación para desarrollo local

## Stack Tecnológico

### Backend
- **FastAPI** 0.104.1 - Framework web asíncrono
- **Python** 3.11 - Lenguaje principal
- **Pydantic** 2.5.0 - Validación de datos
- **SQLAlchemy** 2.0.23 - ORM para base de datos
- **OdooRPC** 0.9.0 - Cliente para API de Odoo

### Base de Datos
- **PostgreSQL** 15 - Sistema de base de datos
- **Alembic** 1.12.1 - Migraciones de base de datos

### ERP
- **Odoo Community** 16.0 - Sistema ERP

### Infraestructura

## Puertos del Servicio

**Configuración de puertos para desarrollo local:**

- **OCR Backend API**: 8001 (FastAPI - Gateway de IA)
- **PostgreSQL**: 5433 (Base de datos compartida)
- **Odoo**: 8069 (ERP Community)
- **Frontend**: 3000 (Next.js - pendiente de implementación)

**Nota sobre compatibilidad multi-proyecto:**
Esta configuración está diseñada para evitar conflictos con otros proyectos Docker activos:
- LLM App usa puerto 8000
- RAG App sugerido en puerto 8002
- Cada proyecto mantiene su propio rango de puertos

- **Docker** 24+ - Contenedorización
- **Docker Compose** 2.20+ - Orquestación

## Estructura del Proyecto

```
oc-enterprise-saas/
├── backend/                    # FastAPI IA Gateway
│   ├── app/
│   │   └── core/
│   │       └── config.py      # Configuración centralizada
│   ├── main.py                # Entry point de la API
│   ├── requirements.txt       # Dependencias Python
│   └── Dockerfile             # Contenedor del backend
├── odoo/                      # Odoo Community
│   ├── addons/                # Addons personalizados (vacío)
│   └── config/
│       └── odoo.conf          # Configuración básica de Odoo
├── postgres/                  # PostgreSQL
│   └── init-multiple-dbs.sh   # Script de inicialización
├── infra/                     # Infraestructura (vacío)
├── docker-compose.yml         # Orquestación Docker
├── .env.example               # Variables de entorno de ejemplo
└── README.md                  # Este archivo
```

### Explicación de carpetas:

- **backend/**: API FastAPI que actuará como gateway de IA para OCR
- **odoo/**: Instancia de Odoo Community con configuración básica
- **postgres/**: Configuración y scripts de inicialización de PostgreSQL
- **infra/**: Configuraciones de infraestructura (Nginx, etc.)

## Variables de Entorno

El proyecto usa un sistema centralizado de variables de entorno:

1. **`.env.example`**: Archivo de ejemplo con todas las variables necesarias
2. **Tipos de variables**:
   - Configuración de PostgreSQL (dos bases de datos separadas)
   - Credenciales de Odoo
   - URLs de conexión entre servicios
   - Configuración de puertos

**IMPORTANTE**: Nunca committear el archivo `.env` real. Copiar `.env.example` a `.env` y ajustar los valores.

## Estado Actual del Proyecto

### ✅ COMPLETADO

- [x] **Infraestructura base Docker Compose**
  - PostgreSQL con script de inicialización de múltiples bases de datos
  - Odoo Community configurado
  - FastAPI backend básico

- [x] **Backend FastAPI mínimo**
  - Entry point funcional con endpoints `/` y `/health`
  - Configuración centralizada con Pydantic Settings
  - Dockerfile para desarrollo con hot-reload

- [x] **PostgreSQL con inicialización múltiple**
  - Script idempotente para crear dos bases de datos separadas
  - Usuarios independientes para Odoo y Backend
  - Healthcheck configurado

- [x] **Odoo Community configurado**
  - Configuración básica para desarrollo
  - Conexión a PostgreSQL establecida
  - Directorios para addons personalizados preparados

### ⏳ PENDIENTE

- [ ] **Frontend Next.js** - Interfaz de usuario SaaS
- [ ] **Lógica OCR** - Procesamiento real de documentos
- [ ] **Integración Odoo ↔ OCR** - Comunicación entre servicios
- [ ] **Base de datos Backend** - Modelos SQLAlchemy
- [ ] **Autenticación y autorización**
- [ ] **Testing y CI/CD**

## Cómo Arrancar el Proyecto en Local

### Prerrequisitos
- Docker 24+ y Docker Compose 2.20+
- Git

### Pasos de instalación

1. **Clonar el repositorio**
   ```bash
   git clone <repo-url>
   cd ocr-enterprise-saas
   ```

2. **Configurar variables de entorno**
   ```bash
   cp .env.example .env
   # Opcional: ajustar valores en .env si es necesario
   ```

3. **Construir y arrancar los servicios**
   ```bash
   docker compose build
   docker compose up
   ```

   **Alternativa para desarrollo:**
   ```bash
   docker compose up --build
   ```

### URLs para verificar

Una vez iniciados los servicios, acceder a:

  - **FastAPI Backend**: http://localhost:8001
    - Endpoint raíz: http://localhost:8001/
    - Health check: http://localhost:8001/health

- **Odoo Community**: http://localhost:8069
  - Página de inicio de Odoo
  - Formulario de creación de base de datos

## Verificaciones Básicas

### Logs esperados

```bash
# Ver logs de todos los servicios
docker compose logs -f

# Ver logs específicos
docker compose logs postgres    # Debe mostrar inicialización de bases de datos
docker compose logs backend     # Debe mostrar "Uvicorn running on http://0.0.0.0:8000"
docker compose logs odoo        # Debe mostrar "HTTP service running on 0.0.0.0:8069"
```

### Comandos de diagnóstico

```bash
# Ver estado de los servicios
docker compose ps

# Verificar red interna
docker network inspect ocr-enterprise-network

# Limpiar todo si hay problemas
docker compose down -v --remove-orphans
```

## Roadmap / Pasos Siguientes

### Fase 1: Infraestructura Base ✅
- [x] Docker Compose con PostgreSQL, Odoo y FastAPI
- [x] Configuración centralizada de variables
- [x] Scripts de inicialización

### Fase 2: Backend Core (PRÓXIMO)
1. **Verificación completa del arranque** - Validar que todos los servicios funcionan
2. **Creación de `app/core/database.py`** - Configuración SQLAlchemy
3. **Primeros modelos de datos** - Entidades para documentos OCR
4. **Primer endpoint OCR básico** - Upload y procesamiento mock

### Fase 3: Integración Odoo
5. **Primer addon Odoo** - Módulo para recibir datos OCR
6. **API Odoo ↔ Backend** - Comunicación bidireccional
7. **Modelos de negocio** - Facturas, proveedores, clientes

### Fase 4: Frontend
8. **Frontend Next.js** - Interfaz de usuario SaaS
9. **Autenticación** - Sistema de usuarios y permisos
10. **Dashboard** - Visualización de documentos procesados

### Fase 5: OCR Real
11. **Integración con motores OCR** - Tesseract, Google Vision, etc.
12. **Procesamiento de documentos reales** - PDF, imágenes, escaneados
13. **Validación y corrección** - Post-procesamiento de texto

### Fase 6: Producción
14. **Hardening** - Seguridad, logging, monitoring
15. **CI/CD** - Pipelines de despliegue
16. **Escalado** - Configuración para múltiples tenants

## Notas Importantes

1. **Estado del proyecto**: En fase inicial de desarrollo. No usar en producción.
2. **Estructura**: Diseñada para crecer incrementalmente sin romper cambios.
3. **Dependencias**: Todas las dependencias están versionadas y documentadas.
4. **Contribuciones**: El proyecto sigue un enfoque modular para facilitar contribuciones.
5. **Documentación**: Este README se actualizará conforme avance el proyecto.

---

**Última actualización**: Fase 1 completada - Infraestructura base lista para desarrollo.
**Próximo hito**: Backend Core con base de datos y primeros endpoints.
```
