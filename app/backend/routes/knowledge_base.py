from fastapi import APIRouter, UploadFile

router = APIRouter(prefix="/knowledge", tags=["knowledge"])


@router.post("/documents")
async def upload_document(file: UploadFile) -> dict:
    return {"filename": file.filename, "status": "queued_for_indexing"}
