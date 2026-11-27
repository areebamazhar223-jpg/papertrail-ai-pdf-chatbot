
import os
import shutil
from fastapi import APIRouter, UploadFile, File, HTTPException

from backend.core.config import UPLOAD_DIR
from backend.services.pdf_loader import load_pdf
from backend.services.text_splitter import split_documents
from backend.services.vector_store import create_vector_store

router = APIRouter()


@router.post("/upload")
async def upload_pdf(files: list[UploadFile] = File(...)):

    if not files:
        raise HTTPException(
            status_code=400,
            detail="Please upload at least one PDF."
        )

    os.makedirs(UPLOAD_DIR, exist_ok=True)

    all_chunks = []
    uploaded_filenames = []

    try:
        for file in files:

            if not file.filename or not file.filename.lower().endswith(".pdf"):
                raise HTTPException(
                    status_code=400,
                    detail="Only PDF files are allowed."
                )

            safe_filename = os.path.basename(file.filename)
            file_path = os.path.join(UPLOAD_DIR, safe_filename)

            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)

            documents = load_pdf(file_path)
            chunks = split_documents(documents)

            if not chunks:
                raise ValueError(
                    f"No readable text found in {safe_filename}"
                )

            for chunk in chunks:
                chunk.metadata["source"] = safe_filename

            all_chunks.extend(chunks)
            uploaded_filenames.append(safe_filename)

        if not all_chunks:
            raise ValueError("No readable text found in PDFs.")

        create_vector_store(all_chunks)

        return {
            "message": "All PDFs uploaded and processed successfully!",
            "filenames": uploaded_filenames,
            "total_files": len(uploaded_filenames),
            "total_chunks": len(all_chunks)
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    finally:
        for file in files:
            await file.close()
