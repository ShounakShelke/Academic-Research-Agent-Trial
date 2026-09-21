from app.models import Experiment
from app.services.reproducibility_service import ReproducibilityService

def test_reproducibility_audit(db_session):
    exp = Experiment(
        id="exp-rep-test",
        project_id="proj-001",
        name="Reproducible Turbofan Baseline",
        model="PPO",
        rmse="14.8 cycles",
        status="COMPLETED",
        seed=42
    )
    db_session.add(exp)
    db_session.commit()
    
    rep_record = ReproducibilityService.audit_experiment_reproducibility("exp-rep-test", db_session)
    assert rep_record.status == "PASSED"
    assert rep_record.random_seed == 42
    assert "cycles" in rep_record.reported_metric
    assert rep_record.details["container_verified"] is True

