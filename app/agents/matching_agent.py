from crewai import Agent
from app.services.llm_service import llm

matching_agent = Agent(
    role="Matching Agent",
    goal="Match resume with job descriptions",
    backstory="Expert ATS matching system",
    llm=llm,
    verbose=True
)