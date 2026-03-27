"""
Task: Hiring Decision

This module defines a task responsible for making the final
hiring decision based on all evaluation signals.
"""

from crewai import Task
from typing import Any


def create_hiring_decision_task(agent: Any) -> Task:
    """
    Create a hiring decision task.

    This task aggregates outputs from skill matching, experience
    evaluation, and bias compliance to generate a final decision.

    Args:
        agent (Any): Hiring recommendation agent.

    Returns:
        Task: Configured CrewAI task for final hiring decision.
    """

    description = (
        "Make a final hiring decision based on the following inputs:\n"
        "- Skill matching results\n"
        "- Experience evaluation\n"
        "- Bias compliance report\n\n"
        "Decision Rules:\n"
        "- Strong skill match and experience → Hire\n"
        "- Moderate match → Consider with lower confidence\n"
        "- Bias detected → Flag or reject\n\n"
        "Return output strictly in JSON format:\n"
        "{\n"
        '  "decision": "Hire/Reject",\n'
        '  "confidence_score": number (0-100),\n'
        '  "justification": "",\n'
        '  "key_strengths": [],\n'
        '  "risks": []\n'
        "}\n\n"
        "Ensure the decision is logical, consistent, and based only on evaluation data."
    )

    return Task(
        description=description,
        expected_output="Structured hiring decision in JSON format",
        agent=agent,
    )