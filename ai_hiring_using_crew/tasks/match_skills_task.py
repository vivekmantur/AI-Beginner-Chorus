"""
Task: Skill Matching

This module defines a task responsible for comparing candidate
skills with job requirements and generating a structured score.
"""

from crewai import Task
from typing import Any


def create_match_skills_task(agent: Any, job_description: str) -> Task:
    """
    Create a skill matching task.

    This task compares candidate skills with the provided job description
    and produces a structured evaluation.

    Args:
        agent (Any): Skill matcher agent.
        job_description (str): Job requirements and description.

    Returns:
        Task: Configured CrewAI task for skill matching.
    """

    description = (
        "Compare the candidate's skills with the job requirements.\n\n"
        "Inputs will include:\n"
        "- Candidate skills list\n"
        "- Job description\n\n"
        "Job Description:\n"
        f"{job_description}\n\n"
        "Evaluation Criteria:\n"
        "- Identify matching skills\n"
        "- Identify missing critical skills\n"
        "- Consider related/transferable skills\n\n"
        "Return output strictly in JSON format:\n"
        "{\n"
        '  "matched_skills": [],\n'
        '  "missing_skills": [],\n'
        '  "match_percentage": number (0-100),\n'
        '  "skill_score": number (0-10),\n'
        '  "summary": ""\n'
        "}\n\n"
        "Ensure scoring is logical and based only on relevant skills."
    )

    return Task(
        description=description,
        expected_output="Structured skill matching result in JSON format",
        agent=agent,
    )