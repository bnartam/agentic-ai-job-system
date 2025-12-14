from crewai import Crew, Task
from app.agents.agents import (
    job_search_agent,
    matching_agent,
    cover_letter_agent,
    interview_agent,
    resume_agent,
    tracker_agent
)

def run_agents(user_input):
    """Create tasks for agents and execute them to find jobs, match resume, generate cover letter, and prepare interview questions."""

    job_task = Task(
        description=f"Find jobs for: {user_input}",
        expected_output="A structured list of relevant job openings with roles, companies, and locations",
        agent=job_search_agent
    )
    match_task = Task(
        description="Match resume with job",
        expected_output="A match score and strengths/weaknesses for each job.",
        agent=matching_agent
    )

    cover_task = Task(
        description="Generate cover letter",
        agent=cover_letter_agent,
        expected_output="A professional personalized cover letter."
    )

    interview_task = Task(
        description="Generate interview questions",
        agent=interview_agent,
        expected_output="A list of technical and HR interview questions with answers."
    )

    crew = Crew(
        agents=[
            job_search_agent,
            matching_agent,
            cover_letter_agent,
            interview_agent
        ],
        tasks=[
            job_task,
            match_task,
            cover_task,
            interview_task
        ]
    )
    result = crew.kickoff()
    return result
