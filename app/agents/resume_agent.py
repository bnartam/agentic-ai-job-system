from crewai import Agent
from app.services.llm_service import llm

resume_agent = Agent(
    role="Resume Optimizer",
    goal="Optimize resume for job descriptions",
    backstory="Expert resume writer for tech roles",
    llm=llm,
    verbose=True
)
