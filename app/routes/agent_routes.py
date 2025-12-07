from fastapi import APIRouter
from app.crew import run_agents

router = APIRouter()

@router.post("/run-agents")
def run_agent_pipeline(user_input: str):
    result = run_agents(user_input)
    return {"result": result}
