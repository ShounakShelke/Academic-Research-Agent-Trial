from sqlalchemy.orm import Session

from app import seed_data
from app.models import AgentRun, Claim, Dataset, Experiment, Paper, ReproducibilityRecord, ResearchProject


def seed_database(db: Session) -> None:
    if db.query(ResearchProject).first():
        return
    db.add_all(ResearchProject(**item) for item in seed_data.PROJECTS)
    db.add_all(Paper(**item) for item in seed_data.PAPERS)
    db.add_all(Dataset(**item) for item in seed_data.DATASETS)
    db.add_all(Experiment(**item) for item in seed_data.EXPERIMENTS)
    db.add_all(Claim(**item) for item in seed_data.CLAIMS)
    db.add_all(AgentRun(**item) for item in seed_data.AGENTS)
    db.add(
        ReproducibilityRecord(
            id="rep-exp-002",
            experiment_id="exp-002",
            environment_verified=True,
            reported_metric="RUL RMSE = 14.8 cycles",
            reproduced_metric="RUL RMSE = 15.1 cycles",
            delta="0.3 cycles",
            status="verified",
        )
    )
    db.commit()
