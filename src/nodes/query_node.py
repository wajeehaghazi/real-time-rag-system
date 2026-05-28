from services.redis import redis_client
from services.chromadb.client import collection
from src.tools.streaming import generate_streaming_response
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


async def process_query(question):

    previous_conversation = await redis_client.get(
        "chat_history"
    )

    if previous_conversation is None:
        previous_conversation = ""

    question_embedding = model.encode(question)

    results = collection.query(
        query_embeddings=[question_embedding.tolist()],
        n_results=2
    )

    retrieved_chunks = results["documents"][0]

    context = "\n".join(retrieved_chunks)

    prompt = f"""
    Previous Conversation:
    {previous_conversation}

    Context:
    {context}

    Question:
    {question}
    """

    return generate_streaming_response(prompt)