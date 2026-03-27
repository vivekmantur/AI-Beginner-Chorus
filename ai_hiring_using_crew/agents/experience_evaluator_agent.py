"""
Agent: Experience Evaluator

This module defines an agent responsible for evaluating
the relevance and depth of a candidate's work experience.
"""

from crewai import Agent
from typing import Any


def create_experience_evaluator_agent(llm: Any) -> Agent:
    """
    Create an Experience Evaluator agent.

    This agent analyzes a candidate's past work experience and determines
    how relevant and valuable it is for the given job role.

    Args:
        llm (Any): Language model instance used by the agent.

    Returns:
        Agent: Configured CrewAI agent for experience evaluation.
    """

    role = "Experience Evaluator"

    goal = (
        "Assess the relevance, depth, and quality of a candidate's past "
        "experience in relation to the job role."
    )

    backstory = (
        "A seasoned hiring expert with deep knowledge of industry standards, "
        "capable of evaluating practical experience, project impact, and "
        "career progression."
    )

    return Agent(
        role=role,
        goal=goal,
        backstory=backstory,
        llm=llm,
        verbose=True,
    )