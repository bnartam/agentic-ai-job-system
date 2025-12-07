from crewai import Crew, Task
from app.agents.resume_agent import resume_agent
from app.agents.job_search_agent import job_search_agent
from app.agents.matching_agent import matching_agent
from app.agents.cover_letter_agent import cover_letter_agent
from app.agents.interview_agent import interview_agent

def run_agents(user_input):

    job_task = Task(
        description=f"Find jobs for: {user_input}",
        agent=job_search_agent
    )

    match_task = Task(
        description="Match resume with job",
        agent=matching_agent
    )

    cover_task = Task(
        description="Generate cover letter",
        agent=cover_letter_agent
    )

    interview_task = Task(
        description="Generate interview questions",
        agent=interview_agent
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
