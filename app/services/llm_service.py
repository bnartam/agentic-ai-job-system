from crewai import LLM
import os
from app.config import GROQ_API_KEY

"""LLM service module that configures and initializes the Groq Llama 3.1 8B language model for agent operations."""
llm = LLM(
    model="groq/llama-3.1-8b-instant",
    api_key=GROQ_API_KEY,
    temperature=0.3,
)
