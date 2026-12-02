
from fastapi import FastAPI, HTTPException

from backend.schemas.request import ResearchRequest, ResearchResponse
from agents.graph import run_agent


app = FastAPI(
    title="AI Research Assistant",
    description="Agentic AI Research Assistant API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "AI Research Assistant API is running"
    }


@app.post("/research", response_model=ResearchResponse)
def research(request: ResearchRequest):

    try:
        result = run_agent(request.goal)

        return ResearchResponse(
            goal=result["goal"],
            plan=result["plan"].model_dump(),
            task_results=result["task_results"],
            errors=result["errors"],
            final_report=result["final_report"]
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
