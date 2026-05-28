from services.chromadb.client import collection

def list_documents():
    data= collection.get()

    metadatas= data["metadatas"]
    unique_files= {}

    for metadata in metadatas:
        filename= metadata["filename"]

        if filename not in unique_files:
            unique_files[filename]=1

        else:
            unique_files[filename] +=1
    
    documents=[]

    for filename, count in unique_files.items():
        documents.append(
            {"filename": filename, 
            "total_chunks": count}
            )
    return documents 