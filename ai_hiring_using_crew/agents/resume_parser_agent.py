"""
Agent: Resume Parser

This module defines an agent responsible for extracting structured
candidate information from raw resume text.
"""

from crewai import Agent
from typing import Any


def create_resume_parser_agent(llm: Any) -> Agent:
    """
    Create a Resume Parser agent.

    This agent processes raw resume text and extracts structured
    candidate information such as skills, experience, education,
    and roles.

    Args:
        llm (Any): Language model instance used by the agent.

    Returns:
        Agent: Configured CrewAI agent for resume parsing.
    """

    role = "Resume Parsing Specialist"

    goal = (
        "Extract structured candidate information from resumes.\n\n"
        "Return output strictly in JSON format with the following fields:\n"
        "{\n"
        '  "name": "",\n'
        '  "skills": [],\n'
        '  "experience_years": number,\n'
        '  "previous_roles": [],\n'
        '  "education": [],\n'
        '  "projects": []\n'
        "}\n\n"
        "Ensure accuracy and avoid missing any relevant details."
    )

    backstory = (
        "An expert in resume analysis with strong ability to interpret "
        "unstructured text and convert it into structured, machine-readable data."
    )

    return Agent(
        role=role,
        goal=goal,
        backstory=backstory,
        llm=llm,
        verbose=True,
    )