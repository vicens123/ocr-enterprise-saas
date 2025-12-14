"""
Configuración centralizada para OCR Enterprise SaaS API.

Usa Pydantic Settings para gestión tipada y segura de variables de entorno.
Variables alineadas exactamente con `.env.example`.
"""

from typing import List
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Configuración principal de la aplicación.
    
    Variables organizadas por secciones:
    1. Entorno
    2. Backend
    3. Odoo
    4. API
    5. Aplicación
    """
    
    # ====================
    # 1. ENTORNO
    # ====================
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    BACKEND_PORT: int = 8000
    
    # ====================
    # 2. BACKEND
    # ====================
    BACKEND_DATABASE_URL: str
    
    # ====================
    # 3. ODOO
    # ====================
    ODOO_URL: str = "http://odoo:8069"
    ODOO_DB_NAME: str = "odoo"
    ODOO_ADMIN_USER: str = "admin"
    ODOO_ADMIN_PASSWORD: str = "admin"
    
    # ====================
    # 4. API
    # ====================
    API_V1_STR: str = "/api/v1"
    BACKEND_CORS_ORIGINS: str = "http://localhost:3000"
    
    # ====================
    # 5. APLICACIÓN
    # ====================
    PROJECT_NAME: str = "OCR Enterprise SaaS"
    VERSION: str = "1.0.0"
    
    @property
    def cors_origins_list(self) -> List[str]:
        """
        Convierte la cadena de orígenes CORS en lista.
        Útil para configuración de middleware.
        """
        if not self.BACKEND_CORS_ORIGINS:
            return []
        return [origin.strip() for origin in self.BACKEND_CORS_ORIGINS.split(",")]
    
    class Config:
        """Configuración de Pydantic."""
        case_sensitive = True
        env_file = ".env"
        env_file_encoding = "utf-8"


# Instancia global de configuración
settings = Settings()


# ============================================
# EJEMPLOS DE USO (como se sugiere en el edit)
# ============================================

# from app.core.config import settings
#
# # Uso en FastAPI app
# app = FastAPI(
#     title=settings.PROJECT_NAME,      # "OCR Enterprise SaaS"
#     version=settings.VERSION,         # "1.0.0"
# )
#
# # Uso en endpoints
# "environment": settings.ENVIRONMENT,  # "development"
# "debug_mode": settings.DEBUG,         # True
#
# # Uso en uvicorn
# port=settings.BACKEND_PORT,           # 8000
# reload=settings.DEBUG,                # True
