"""
Task: Resume Parsing

This module defines a task responsible for extracting structured
candidate information from raw resume text.
"""

from crewai import Task
from typing import Any


def create_parse_resume_task(agent: Any, resume_text: str) -> Task:
    """
    Create a resume parsing task.

    This task processes raw resume text and extracts structured
    candidate details.

    Args:
        agent (Any): Resume parser agent.
        resume_text (str): Raw resume content.

    Returns:
        Task: Configured CrewAI task for resume parsing.
    """

    description = (
        "Analyze the provided resume and extract candidate details.\n\n"
        "Resume:\n"
        f"{resume_text}\n\n"
        "Extract the following information:\n"
        "- Candidate name\n"
        "- Skills (list)\n"
        "- Total years of experience (number)\n"
        "- Education (list)\n"
        "- Previous roles (list)\n"
        "- Projects (if available)\n\n"
        "Return output strictly in JSON format:\n"
        "{\n"
        '  "name": "",\n'
        '  "skills": [],\n'
        '  "experience_years": number,\n'
        '  "education": [],\n'
        '  "previous_roles": [],\n'
        '  "projects": []\n'
        "}\n\n"
        "Rules:\n"
        "- Do not leave fields empty if information is available\n"
        "- Use [] for missing lists\n"
        "- Use null for missing scalar values\n"
        "- Do not add assumptions\n"
    )

    return Task(
        description=description,
        expected_output="Structured resume data in JSON format",
        agent=agent,
    )