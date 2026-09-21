from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import ResearchSession, ChatMessage
from app.schemas import ChatMessageIn, ChatResponse
from app.services.chat_service import ChatService

router = APIRouter(prefix="/api/chat", tags=["Terminal Chat"])

@router.post("", response_model=ChatResponse)
def send_chat_message(chat_in: ChatMessageIn, db: Session = Depends(get_db)):
    return ChatService.process_message(chat_in, db)

@router.get("/sessions")
def list_sessions(db: Session = Depends(get_db)):
    sessions = db.query(ResearchSession).order_by(ResearchSession.created_at.desc()).all()
    return [{
        "id": s.id,
        "project_id": s.project_id,
        "title": s.title,
        "model": s.model,
        "provider": s.provider,
        "created_at": s.created_at,
        "message_count": len(s.messages)
    } for s in sessions]

@router.get("/sessions/{session_id}/messages")
def get_session_messages(session_id: str, db: Session = Depends(get_db)):
    session = db.query(ResearchSession).filter(ResearchSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found.")
        
    messages = db.query(ChatMessage).filter(ChatMessage.session_id == session_id).order_by(ChatMessage.created_at.asc()).all()
    return [{
        "id": m.id,
        "timestamp": m.created_at.strftime("%H:%M:%S"),
        "type": m.sender_type,
        "cmd": m.cmd,
        "agentName": m.agent_name,
        "modelUsed": m.model_used,
        "content": m.content,
        "summary": m.summary,
        "reasoning": m.reasoning,
        "toolCall": m.tool_call,
        "sources": m.sources or [],
        "evidence": m.evidence,
        "tokens": m.tokens,
        "latency": m.latency,
        "status": m.status
    } for m in messages]
