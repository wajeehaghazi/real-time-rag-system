from fastapi import APIRouter, UploadFile

from src.nodes.upload_node import process_document


router = APIRouter()


@router.post("/upload")
async def upload_file(file: UploadFile):

    file_path = f"uploads/{file.filename}"

    content = await file.read()

    with open(file_path, "wb") as f:
        f.write(content)

    total_chunks = process_document(
        file_path,
        file.filename
    )

    return {
        "message": "PDF processed successfully",
        "filename": file.filename,
        "total_chunks": total_chunks
    }