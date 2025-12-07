from crewai import Agent
from app.services.llm_service import llm

cover_letter_agent = Agent(
    role="Cover Letter Generator",
    goal="Generate personalized cover letters",
    backstory="Professional HR content writer",
    llm=llm,
    verbose=True
)
