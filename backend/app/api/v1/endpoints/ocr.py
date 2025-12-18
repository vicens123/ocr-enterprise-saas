"""
Endpoint OCR (API v1).
Este módulo:
- Recibe documentos vía HTTP
- Llama al servicio OCR
- Devuelve respuesta estructurada
NO contiene lógica de negocio.
"""
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.ocr_service import ocr_service
from app.schemas.ocr import OCRParseResponse

router = APIRouter(
    prefix="/ocr",
    tags=["ocr"],
)

@router.post(
    "/parse",
    response_model=OCRParseResponse,
    summary="Procesar documento mediante OCR",
)
async def parse_document(
    file: UploadFile = File(...),
) -> OCRParseResponse:
    """
    Recibe un documento y devuelve datos estructurados.
    """
    if not file.filename:
        raise HTTPException(status_code=400, detail="Archivo no válido")
    
    file_content = await file.read()
    
    if not file_content:
        raise HTTPException(status_code=400, detail="Archivo vacío")
    
    try:
        return ocr_service.process_document(
            file_content=file_content,
            document_type="invoice",
        )
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Error procesando documento: {exc}",
        )