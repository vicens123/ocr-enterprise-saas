"""
Servicio OCR simulado.
Responsabilidades:
- Simular extracción de texto (OCR)
- Simular estructuración de datos (LLM)
- Devolver un OCRParseResponse coherente
NOTA:
Este servicio NO depende de FastAPI.
Es lógica de negocio pura.
"""
import time
from app.schemas.ocr import (
ExtractedText,
StructuredData,
OCRParseResponse,
)

class OCRService:
    """
    Servicio principal de procesamiento OCR.
    """
    def process_document(
        self,
        file_content: bytes,
        document_type: str,
        expected_fields: list[str] | None = None,
    ) -> OCRParseResponse:
        """
        Procesa un documento y devuelve datos estructurados simulados.
        """
        start_time = time.time()
        
        # --- OCR SIMULADO ---
        extracted_text = ExtractedText(
            raw_text="Factura ejemplo emitida por Proveedor S.A. Total: 1.250,00 EUR",
            confidence=0.95,
            page_count=1,
        )
        
        # --- LLM SIMULADO ---
        structured_data = StructuredData(
            document_type=document_type,
            supplier_name="Proveedor S.A.",
            supplier_tax_id="B12345678",
            total_amount=1250.00,
            tax_amount=262.50,
            currency="EUR",
            invoice_number="F-2024-001",
        )
        
        processing_time_ms = int((time.time() - start_time) * 1000)
        
        return OCRParseResponse(
            success=True,
            processing_time_ms=processing_time_ms,
            extraction=extracted_text,
            structured_data=structured_data,
            document_type=document_type,
            confidence_score=0.93,
            odoo_ready=True,
            suggested_model="account.move",
        )

# Instancia única reutilizable
ocr_service = OCRService()