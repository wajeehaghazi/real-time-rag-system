from src.tools.document_loader import load_pdf
from src.tools.text_chunker import chunk_text
from src.tools.embedder import create_embeddings
from services.chromadb.client import collection

from utils.logger import logger

def process_document(file_path):
    logger.info("Extracting text....")

    text= load_pdf(file_path)
    logger.info("Text extraction completed.")

    chunks=chunk_text(text)
    logger.info("Text splitting completed.")

    embeddings= create_embeddings(chunks)
    logger.info("Embeddings created.")

    ids=[]
    for i in range(len(chunks)):
        ids.append(f"{file_path}_{i}")

    metadatas=[]
    for i in range(len(chunks)):
        metadatas.append(
            {
                "filename": filename,
                "chunk_index": i
            }
        )
        collection.add(
            documents= chunks,
            embeddings= embeddings.tolist(),
            ids= ids,
            metadatas= metadatas
         )

        logger.info("Data added to ChromaDB collection.")
        return len(chunks)
    

