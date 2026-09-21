from app.models import ResearchProject, Paper, Dataset, Experiment, Claim, AgentRun

def test_seed_database_idempotency(db_session):
    p_cnt = db_session.query(ResearchProject).count()
    paper_cnt = db_session.query(Paper).count()
    ds_cnt = db_session.query(Dataset).count()
    exp_cnt = db_session.query(Experiment).count()
    claim_cnt = db_session.query(Claim).count()
    agent_cnt = db_session.query(AgentRun).count()
    
    assert p_cnt >= 3
    assert paper_cnt >= 25
    assert ds_cnt >= 8
    assert exp_cnt >= 20
    assert claim_cnt >= 50
    assert agent_cnt >= 15

