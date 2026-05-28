from fastapi import APIRouter, WebSocket
from fastapi import WebSocketDisconnect
from fastapi.responses import StreamingResponse

from schemas.query_schema import QueryRequest

from src.nodes.query_node import process_query

from services.connection_manager import ConnectionManager


router = APIRouter()

manager = ConnectionManager()


@router.post("/stream-query")
async def stream_query(request: QueryRequest):

    response_stream = process_query(
        request.question
    )

    return StreamingResponse(
        response_stream,
        media_type="text/plain"
    )


@router.websocket("/ws")
async def websocket_chat(websocket: WebSocket):

    await manager.connect(websocket)

    try:

        while True:

            question = await websocket.receive_text()

            response_stream = process_query(
                question
            )

            for chunk in response_stream:

                await manager.send_message(
                    websocket,
                    chunk
                )

    except WebSocketDisconnect:

        manager.disconnect(websocket)

        print("Client disconnected")