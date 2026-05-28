from services.chromadb.client import collection
from utils.custom_exception import DocumentNotFoundError

def delete_document(filename: str):
    data= collection.get()

    ids_to_delete= []
    for i in range (len(data["metadatas"])):
        matadata= data["metadatas"][i]

        if matadata["filename"] == filename:
            ids_to_delete.append(data["ids"][i])

        if len(ids_to_delete) == 0:
        raise DocumentNotFoundError(
            f"{filename} does not exist"
        )

    collection.delete(ids= ids_to_delete)
    return {"message": f"{filename} and its chunks have been deleted successfully."}
