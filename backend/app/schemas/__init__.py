from pydantic import BaseModel, ConfigDict


class ApiMessage(BaseModel):
    status: str = "ok"


class ChatRequest(BaseModel):
    message: str
    model: str | None = None
    provider: str | None = None
    session_id: str | None = None


class ExperimentRunRequest(BaseModel):
    seed: int = 42
    parameters: dict = {}


class StatisticsRequest(BaseModel):
    a: list[float]
    b: list[float]
    test: str = "welch"


class OrmModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)
