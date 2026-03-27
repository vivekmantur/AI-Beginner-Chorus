"""
Task: Experience Evaluation

This module defines a task responsible for evaluating
the relevance and quality of a candidate's experience.
"""

from crewai import Task
from typing import Any


def create_evaluate_experience_task(agent: Any) -> Task:
    """
    Create an experience evaluation task.

    This task analyzes the candidate's past experience in relation
    to the job requirements and provides a structured evaluation.

    Args:
        agent (Any): Experience evaluator agent.

    Returns:
        Task: Configured CrewAI task for experience evaluation.
    """

    description = (
        "Evaluate the candidate's past experience based on:\n"
        "- Relevance to the job role\n"
        "- Depth of work\n"
        "- Career progression\n\n"
        "Inputs will include:\n"
        "- Candidate experience details\n"
        "- Job role requirements\n\n"
        "Return output strictly in JSON format:\n"
        "{\n"
        '  "experience_summary": "",\n'
        '  "seniority_level": "Junior/Mid/Senior",\n'
        '  "experience_score": number (0-10),\n'
        '  "key_strengths": [],\n'
        '  "gaps": []\n'
        "}\n\n"
        "Ensure scoring is consistent and based only on relevant experience."
    )

    return Task(
        description=description,
        expected_output="Structured experience evaluation in JSON format",
        agent=agent,
    )