from random import Random


def run_experiment(experiment: dict, seed: int = 42) -> dict:
    rng = Random(seed)
    rmse = max(8.0, float(experiment["rmse"].split()[0]) + rng.uniform(-0.6, 0.4))
    mae = max(5.0, float(experiment["mae"].split()[0]) + rng.uniform(-0.4, 0.3))
    r2 = min(0.98, max(0.4, float(experiment["r2"]) + rng.uniform(-0.01, 0.015)))
    return {
        "experimentId": experiment["id"],
        "status": "completed",
        "metrics": {
            "rmse": round(rmse, 2),
            "mae": round(mae, 2),
            "r2": round(r2, 3),
            "accuracy": round(0.81 + rng.random() * 0.08, 3),
            "f1": round(0.78 + rng.random() * 0.1, 3),
            "rlReward": round(-13.5 + rng.random() * 3.0, 2),
        },
        "artifacts": ["metrics.json", "reproducibility-ledger.json"],
    }
