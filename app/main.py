"""FastAPI application for Agentic AI Job Bot that handles routing for job searching, resume building, cover letters, interview prep, and application tracking."""

from fastapi import FastAPI
from app.routes.agent_routes import router

app = FastAPI(title="Agentic AI Job Bot")

app.include_router(router)
