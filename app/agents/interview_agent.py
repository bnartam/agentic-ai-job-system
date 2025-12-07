from crewai import Agent
from app.services.llm_service import llm

interview_agent = Agent(
    role="Interview Coach",
    goal="Generate interview questions and answers",
    backstory="Senior technical interviewer",
    llm=llm,
    verbose=True
)
