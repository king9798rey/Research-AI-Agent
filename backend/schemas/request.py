
from pydantic import BaseModel, Field


class ResearchRequest(BaseModel):
    goal: str = Field(
        min_length=5,
        description="Research goal provided by the user"
    )


class ResearchResponse(BaseModel):
    goal: str
    plan: dict
    task_results: list[dict]
    errors: list[dict]
    final_report: str
