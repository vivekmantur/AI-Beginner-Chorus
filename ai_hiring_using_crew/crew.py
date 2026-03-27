"""
Crew: Hiring Pipeline

This module defines the orchestration of agents and tasks
for the AI hiring system.
"""

from crewai import Crew
from typing import List, Any


def create_hiring_crew(agents: List[Any], tasks: List[Any]) -> Crew:
    """
    Create the hiring crew pipeline.

    This crew coordinates all agents and tasks involved in
    the hiring process, ensuring a structured execution flow.

    Args:
        agents (List[Any]): List of CrewAI agents.
        tasks (List[Any]): List of CrewAI tasks in execution order.

    Returns:
        Crew: Configured CrewAI crew instance.
    """

    return Crew(
        agents=agents,
        tasks=tasks,
        verbose=True,
        process="sequential",  # Ensures step-by-step execution
    )