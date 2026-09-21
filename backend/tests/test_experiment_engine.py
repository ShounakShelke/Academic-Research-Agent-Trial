from app.models import Experiment
from app.services.experiment_service import ExperimentService

def test_ml_experiment_execution():
    exp_rf = Experiment(
        id="exp-test-rf",
        project_id="proj-001",
        name="Random Forest Baseline",
        model="Random Forest",
        model_family="ML",
        parameters={"n_estimators": 30},
        seed=42
    )
    
    res = ExperimentService.run_experiment(exp_rf)
    assert res["status"] == "COMPLETED"
    assert "rmse" in res
    assert "mae" in res
    assert "r2" in res
    assert res["rmse"] is not None
    assert "cycles" in res["rmse"]

def test_rl_experiment_execution():
    exp_rl = Experiment(
        id="exp-test-rl",
        project_id="proj-001",
        name="PPO Turbofan Policy",
        model="PPO",
        model_family="RL",
        parameters={"lr": 0.0003, "episodes": 20},
        seed=42
    )
    
    res = ExperimentService.run_experiment(exp_rl)
    assert res["status"] == "COMPLETED"
    assert "mean_reward" in res["metrics"]
    assert "maintenance_cost_saved" in res["metrics"]
    assert float(res["metrics"]["r2"]) >= 0.85

