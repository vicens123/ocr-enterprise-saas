"""
OCR Enterprise SaaS - FastAPI IA Gateway

Punto de entrada mínimo de la API.
"""

from fastapi import FastAPI
from typing import Dict, Any

from app.core.config import settings
from app.api.v1.endpoints.ocr import router as ocr_router

# Crear aplicación FastAPI básica
app = FastAPI(
    title=settings.PROJECT_NAME,
    description="API Gateway para procesamiento OCR empresarial",
    version=settings.VERSION,
)

# Incluir router OCR
app.include_router(ocr_router, prefix="/api/v1")


@app.get("/", tags=["root"])
async def root() -> Dict[str, Any]:
    """
    Endpoint raíz para verificar que la API está funcionando.
    """
    return {
        "message": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "status": "operational",
        "phase": "initial",
        "environment": settings.ENVIRONMENT,
    }


@app.get("/health", tags=["health"])
async def health_check() -> Dict[str, Any]:
    """
    Endpoint de verificación de salud básica.
    """
    return {
        "status": "healthy",
        "service": "ocr-api",
        "environment": settings.ENVIRONMENT,
        "debug_mode": settings.DEBUG,
    }


if __name__ == "__main__":
    import uvicorn
    
    # Configuración desde settings
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=settings.BACKEND_PORT,
        reload=settings.DEBUG,
    )
"""
