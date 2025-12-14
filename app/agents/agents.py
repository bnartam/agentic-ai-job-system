from crewai import Agent
from app.services.llm_service import llm

"""Consolidated agents module for the Agentic AI Job Bot system."""

# Job Search Agent
job_search_agent = Agent(
    role="Job Search Agent",
    goal="Find relevant jobs for user",
    backstory="Expert job market researcher",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

# Matching Agent
matching_agent = Agent(
    role="Matching Agent",
    goal="Match resume with job descriptions",
    backstory="Expert ATS matching system",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

# Cover Letter Agent
cover_letter_agent = Agent(
    role="Cover Letter Generator",
    goal="Generate personalized cover letters",
    backstory="Professional HR content writer",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

# Interview Agent
interview_agent = Agent(
    role="Interview Coach",
    goal="Generate interview questions and answers",
    backstory="Senior technical interviewer",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

# Resume Agent
resume_agent = Agent(
    role="Resume Optimizer",
    goal="Optimize resume for job descriptions",
    backstory="Expert resume writer for tech roles",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

# Tracker Agent
tracker_agent = Agent(
    role="Application Tracker",
    goal="Track job application progress",
    backstory="HR automation system",
    llm=llm,
    verbose=True,
    allow_delegation=False
)
