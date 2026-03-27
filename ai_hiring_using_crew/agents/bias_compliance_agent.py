"""
Agent: Bias Compliance Auditor

This module defines an agent responsible for detecting and mitigating
bias in hiring decisions.
"""

from crewai import Agent
from typing import Any


def create_bias_compliance_agent(llm: Any) -> Agent:
    """
    Create a Bias & Compliance Auditor agent.

    This agent ensures that hiring decisions are fair and free from
    bias related to age, gender, ethnicity, or background.

    Args:
        llm (Any): Language model instance used by the agent.

    Returns:
        Agent: Configured CrewAI agent for bias evaluation.
    """

    role = "Bias & Compliance Auditor"

    goal = (
        "Ensure that hiring evaluations are fair, unbiased, and comply "
        "with ethical hiring standards."
    )

    backstory = (
        "An expert in ethical AI and hiring practices, specializing in detecting "
        "and eliminating bias related to age, gender, ethnicity, and background."
    )

    return Agent(
        role=role,
        goal=goal,
        backstory=backstory,
        llm=llm,
        verbose=True,
    )