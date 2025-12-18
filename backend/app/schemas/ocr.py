"""
Esquemas Pydantic para el módulo OCR.

Define las estructuras de datos para:
- Texto extraído por OCR
- Datos estructurados por LLM
- Respuestas de la API
- Errores de negocio
"""

from typing import Optional, List, Dict, Any
from datetime import date
from pydantic import BaseModel, Field


class ExtractedText(BaseModel):
    """
    Texto extraído del documento por el OCR.
    
    En la fase simulada, contendrá texto de ejemplo.
    """
    raw_text: str = Field(..., description="Texto crudo extraído por OCR")
    confidence: float = Field(
        default=0.95,
        description="Nivel de confianza de la extracción (0-1)"
    )
    page_count: int = Field(
        default=1,
        description="Número de páginas procesadas"
    )


class StructuredData(BaseModel):
    """
    Datos estructurados después del procesamiento por LLM.
    
    Ejemplo para facturas. En la fase simulada, contendrá datos de ejemplo.
    """
    # Información del documento
    document_type: str = Field(..., description="Tipo de documento identificado")
    document_date: Optional[date] = Field(None, description="Fecha del documento")
    
    # Entidades comerciales
    supplier_name: Optional[str] = Field(None, description="Nombre del proveedor")
    supplier_tax_id: Optional[str] = Field(None, description="NIF/CIF del proveedor")
    customer_name: Optional[str] = Field(None, description="Nombre del cliente")
    
    # Información financiera
    total_amount: Optional[float] = Field(None, description="Importe total")
    tax_amount: Optional[float] = Field(None, description="Importe de impuestos")
    currency: Optional[str] = Field(None, description="Moneda (EUR, USD, etc.)")
    
    # Información del documento
    invoice_number: Optional[str] = Field(None, description="Número de factura")
    payment_terms: Optional[str] = Field(None, description="Términos de pago")
    
    # Campos adicionales
    line_items: Optional[List[Dict[str, Any]]] = Field(
        default=None,
        description="Líneas de detalle (productos/servicios)"
    )
    metadata: Dict[str, Any] = Field(
        default_factory=dict,
        description="Metadatos adicionales extraídos"
    )


class OCRParseResponse(BaseModel):
    """
    Respuesta completa del endpoint de parseo OCR.
    """
    success: bool = Field(..., description="Indica si el procesamiento fue exitoso")
    processing_time_ms: int = Field(..., description="Tiempo de procesamiento en ms")
    
    # Etapas del procesamiento
    extraction: ExtractedText = Field(..., description="Resultado de la extracción OCR")
    structured_data: StructuredData = Field(..., description="Datos estructurados por LLM")
    
    # Metadatos
    document_type: str = Field(..., description="Tipo de documento procesado")
    confidence_score: float = Field(
        ...,
        description="Puntuación de confianza general (0-1)"
    )
    
    # Información para integración con Odoo
    odoo_ready: bool = Field(
        default=True,
        description="Indica si los datos están listos para importar a Odoo"
    )
    suggested_model: str = Field(
        default="account.move",
        description="Modelo de Odoo sugerido para la importación"
    )


class ErrorResponse(BaseModel):
    """
    Esquema para respuestas de error de negocio.
    
    NOTA: Este esquema se usa solo para errores de lógica de negocio.
    Los errores HTTP estándar (400, 404, 500) se manejan con HTTPException.
    """
    success: bool = Field(default=False)
    error: str = Field(..., description="Descripción del error de negocio")
    error_code: str = Field(..., description="Código de error identificado")
    details: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Detalles adicionales del error"
    )
"""