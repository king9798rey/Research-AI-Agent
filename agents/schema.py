
from pydantic import BaseModel, Field


class Task(BaseModel):
    task_id: int

    problem_statement: str

    tool: str

    input: str = Field(
        default="",
        description="Input required by the selected tool"
    )

    expected_output: str


class Plan(BaseModel):
    goal: str

    tasks: list[Task]
