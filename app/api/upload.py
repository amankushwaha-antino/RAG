from fastapi import APIRouter, UploadFile, File
from app.core.config import PDF_DIR
from app.services.rag_service import ingest_pdf
import shutil
import os

router = APIRouter()


@router.post("/upload")
async def upload_pdfs(files: list[UploadFile] = File(...)):
    """
    Supports:
    - single PDF upload
    - multiple PDF uploads at once
    """

    processed_files = []

    for file in files:
        file_path = os.path.join(PDF_DIR, file.filename)

        with open(file_path, "wb") as f:
            shutil.copyfileobj(file.file, f)

        ingest_pdf(file_path)
        processed_files.append(file.filename)

    return {
        "message": "PDFs processed and indexed successfully",
        "files": processed_files
    }
