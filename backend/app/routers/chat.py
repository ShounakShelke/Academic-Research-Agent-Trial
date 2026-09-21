from fastapi import APIRouter

from app.schemas import ChatRequest
from app.services.chat_service import execute_chat

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("")
def chat(request: ChatRequest):
    return execute_chat(request.message, request.model, request.provider)


@router.get("/sessions")
def sessions():
    return [{"id": "session-default", "title": "Default Research Session"}]


@router.get("/sessions/{session_id}")
def get_session(session_id: str):
    return {"id": session_id, "title": "Default Research Session"}


@router.get("/sessions/{session_id}/messages")
def get_messages(session_id: str):
    return {"sessionId": session_id, "messages": []}
