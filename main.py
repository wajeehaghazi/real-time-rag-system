from fastapi import FastAPI

from api.upload_api import router as upload_router
from api.query_api import router as query_router
from api.document_api import router as document_router


app = FastAPI()


app.include_router(upload_router)
app.include_router(query_router)
app.include_router(document_router)