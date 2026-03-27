"""
Task: Bias Compliance Check

This module defines a task responsible for ensuring that
the hiring evaluation is fair and free from bias.
"""

from crewai import Task
from typing import Any


def create_bias_check_task(agent: Any) -> Task:
    """
    Create a bias compliance checking task.

    This task reviews the outputs of previous evaluation stages
    (skills, experience, and hiring decision) and ensures that
    no unfair bias is present.

    Args:
        agent (Any): Bias compliance agent.

    Returns:
        Task: Configured CrewAI task for bias evaluation.
    """

    description = (
        "Review the complete hiring evaluation, including skill matching, "
        "experience assessment, and final decision.\n\n"
        "Ensure that:\n"
        "- No bias related to age, gender, ethnicity, education, or background exists\n"
        "- The decision is fair, consistent, and based only on relevant qualifications\n\n"
        "Return output strictly in JSON format:\n"
        "{\n"
        '  "bias_detected": true/false,\n'
        '  "bias_issues": [],\n'
        '  "fairness_score": number (0-10),\n'
        '  "final_compliance_status": "Compliant/Needs Review",\n'
        '  "remarks": ""\n'
        "}"
    )

    return Task(
        description=description,
        expected_output="Structured bias compliance evaluation in JSON format",
        agent=agent,
    )