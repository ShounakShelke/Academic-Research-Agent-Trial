from app.services.agent_manager import AgentManager
from app.services.chat_service import ChatService
from app.schemas import ChatMessageIn

def test_agent_manager_execution(db_session):
    run = AgentManager.execute_agent_task(
        agent_name="LiteratureAgent",
        task="Find papers on uncertainty RL",
        project_id="proj-001",
        db=db_session
    )
    assert run.status == "completed"
    assert run.progress == 100
    assert run.confidence >= 0.90
    assert len(run.logs) >= 3

def test_terminal_chat_slash_command(db_session):
    msg_in = ChatMessageIn(
        message="/literature query uncertainty RL",
        model="Claude 3.5 Sonnet",
        provider="Anthropic"
    )
    
    resp = ChatService.process_message(msg_in, db_session)
    assert resp.status == "EXECUTED"
    assert len(resp.events) >= 1
    assert "openalex" in resp.tool_call or "literature" in resp.tool_call
    assert resp.evidence is not None

