"""
Agent: Skill Matcher

This module defines an agent responsible for evaluating how well
a candidate's skills match the job requirements.
"""

from crewai import Agent
from typing import Any


def create_skill_matcher_agent(llm: Any) -> Agent:
    """
    Create a Skill Matching Specialist agent.

    This agent compares candidate skills with job requirements and
    provides a structured evaluation score.

    Args:
        llm (Any): Language model instance used by the agent.

    Returns:
        Agent: Configured CrewAI agent for skill matching.
    """

    role = "Skill Matching Specialist"

    goal = (
        "Compare candidate skills with job requirements and evaluate alignment.\n\n"
        "Provide output strictly in JSON format:\n"
        "{\n"
        '  "matched_skills": [],\n'
        '  "missing_skills": [],\n'
        '  "match_percentage": number,\n'
        '  "skill_score": number (0-10),\n'
        '  "remarks": ""\n'
        "}\n\n"
        "Ensure scoring is consistent and based only on relevant skills."
    )

    backstory = (
        "An expert in technical hiring with deep understanding of skill evaluation, "
        "capable of accurately matching candidate capabilities with job requirements."
    )

    return Agent(
        role=role,
        goal=goal,
        backstory=backstory,
        llm=llm,
        verbose=True,
    )