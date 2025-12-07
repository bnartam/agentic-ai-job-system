from crewai import Agent
from app.services.llm_service import llm

job_search_agent = Agent(
    role="Job Search Agent",
    goal="Find relevant jobs for user",
    backstory="Expert job market researcher",
    llm=llm,
    verbose=True
)
