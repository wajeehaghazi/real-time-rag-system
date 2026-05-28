from fastapi import APIRouter

from src.nodes.delete_node import delete_document


router = APIRouter()


@router.delete("/documents/{filename}")
def remove_document(filename: str):

    deleted_counts = delete_document(filename)

    return {
        "message": "Document deleted",
        "deleted_chunks": deleted_counts
    }