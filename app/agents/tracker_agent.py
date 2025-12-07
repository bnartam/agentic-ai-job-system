from crewai import Agent
from app.services.llm_service import llm

tracker_agent = Agent(
    role="Application Tracker",
    goal="Track job application progress",
    backstory="HR automation system",
    llm=llm,
    verbose=True
)
