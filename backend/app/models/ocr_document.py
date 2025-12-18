"""
Modelo de dominio para documentos procesados por OCR.

Representa el resultado del procesamiento OCR-LLM,
incluyendo texto extraído y datos estructurados.
"""

import uuid
from datetime import datetime
from sqlalchemy import Column, String, Float, Boolean, DateTime, JSON
from sqlalchemy.dialects.postgresql import UUID

from app.core.database import Base


class OCRDocument(Base):
    """
    Modelo principal para documentos procesados por OCR.
    
    Almacena:
    - Metadatos del documento
    - Texto extraído por OCR
    - Datos estructurados por LLM
    - Estado de integración con Odoo
    """
    __tablename__ = "ocr_documents"

    # ID único universal (UUID) - Justificación:
    # - Evita problemas de secuencias en distribuciones
    # - Más seguro que IDs secuenciales
    # - Compatible con PostgreSQL nativamente
    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        index=True,
        nullable=False,
    )

    # Tipo de documento procesado
    # Ej: invoice, receipt, contract, identification
    document_type = Column(
        String(50),
        nullable=False,
        index=True,
        comment="Tipo de documento (invoice, receipt, contract, etc.)",
    )

    # Texto crudo extraído por OCR
    raw_text = Column(
        String,
        nullable=False,
        comment="Texto crudo extraído por el motor OCR",
    )

    # Datos estructurados por LLM
    # Almacenado como JSON para flexibilidad
    structured_data = Column(
        JSON,
        nullable=False,
        comment="Datos estructurados generados por el LLM",
    )

    # Puntuación de confianza del procesamiento
    confidence_score = Column(
        Float,
        nullable=False,
        default=0.0,
        comment="Puntuación de confianza general del procesamiento (0-1)",
    )

    # Estado de preparación para Odoo
    odoo_ready = Column(
        Boolean,
        nullable=False,
        default=False,
        index=True,
        comment="Indica si los datos están listos para importar a Odoo",
    )

    # Modelo de Odoo sugerido
    suggested_odoo_model = Column(
        String(100),
        nullable=True,
        comment="Modelo de Odoo sugerido para la importación",
    )

    # Fecha de creación del registro
    created_at = Column(
        DateTime,
        nullable=False,
        default=datetime.utcnow,
        index=True,
        comment="Fecha y hora de creación del registro",
    )

    # Fecha de última actualización
    updated_at = Column(
        DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        comment="Fecha y hora de última actualización",
    )

    def __repr__(self) -> str:
        """Representación legible del modelo."""
        return f"<OCRDocument(id={self.id}, type={self.document_type}, confidence={self.confidence_score})>"
"""