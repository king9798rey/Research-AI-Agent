from agents.schema import Plan
from typing import TypedDict , Optional

class AgentState(TypedDict):
    goal: str
    plan: Optional[Plan]
    current_task_index: int
    task_results:list[dict]
    errors: list[dict]
    final_report: str

