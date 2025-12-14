from fastapi import APIRouter
from app.crew import run_agents

router = APIRouter()

@router.post("/run-agents")
def run_agent_pipeline(user_input: str):
    """Execute the agent service with the provided user input and return results."""
    result = run_agents(user_input)
    return {"result": result}
