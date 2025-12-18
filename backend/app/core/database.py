"""
Configuración de base de datos para OCR Enterprise SaaS.

Usa SQLAlchemy 2.0 para gestión de base de datos.
Configuración centralizada y reutilizable en servicios y repositorios.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.core.config import settings

# Crear motor de base de datos
# Usa la URL de configuración centralizada
engine = create_engine(
    settings.BACKEND_DATABASE_URL,
    # Configuración recomendada para PostgreSQL
    pool_pre_ping=True,  # Verifica conexión antes de usar
    echo=settings.DEBUG,  # Muestra SQL en modo debug
)

# Fábrica de sesiones
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

# Base declarativa para modelos
Base = declarative_base()


def get_db():
    """
    Proveedor de sesión de base de datos para dependencias FastAPI.
    
    Uso en endpoints:
    ```
    from app.core.database import get_db
    
    @app.get("/items")
    def read_items(db: Session = Depends(get_db)):
        # Usar db aquí
    ```
    
    NOTA: Esta función NO debe ser usada directamente en servicios.
    Los servicios deben usar SessionLocal() directamente.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
"""