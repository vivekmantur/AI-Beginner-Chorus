"""
Agent: Hiring Recommendation Agent

This module defines an agent responsible for making the final
hiring decision based on all evaluation signals.
"""

from crewai import Agent
from typing import Any


def create_hiring_recommendation_agent(llm: Any) -> Agent:
    """
    Create a Hiring Recommendation Agent.

    This agent aggregates outputs from multiple evaluators such as
    skill matching, experience evaluation, and bias compliance,
    and produces a final hiring decision.

    Args:
        llm (Any): Language model instance used by the agent.

    Returns:
        Agent: Configured CrewAI agent for hiring decisions.
    """

    role = "Hiring Recommendation Specialist"

    goal = (
        "Analyze all evaluation inputs (skills, experience, and bias checks) "
        "and make a clear, justified hiring decision."
    )

    backstory = (
        "A senior hiring expert with years of experience in recruitment, "
        "specializing in making balanced, data-driven hiring decisions "
        "while ensuring fairness and consistency."
    )

    return Agent(
        role=role,
        goal=goal,
        backstory=backstory,
        llm=llm,
        verbose=True,
    )