"""
Main Entry: AI Hiring System

Runs the end-to-end hiring pipeline using CrewAI.
"""

from dotenv import load_dotenv
from crewai.llm import LLM

# Agents
from agents.resume_parser_agent import create_resume_parser_agent
from agents.skill_matcher_agent import create_skill_matcher_agent
from agents.experience_evaluator_agent import create_experience_evaluator_agent
from agents.bias_compliance_agent import create_bias_compliance_agent
from agents.hiring_recommendation_agent import create_hiring_recommendation_agent

# Tasks
from tasks.parse_resume_task import create_parse_resume_task
from tasks.match_skills_task import create_match_skills_task
from tasks.evaluate_experience_task import create_evaluate_experience_task
from tasks.bias_check_task import create_bias_check_task
from tasks.hiring_decision_task import create_hiring_decision_task

# Crew
from crew import create_hiring_crew


def main() -> None:
    """Run the AI hiring pipeline."""

    load_dotenv()
    print("🔥 Starting AI Hiring Crew...\n")

    # Initialize LLM
    llm = LLM(model="groq/llama-3.1-8b-instant")

    # Create agents
    parser = create_resume_parser_agent(llm)
    matcher = create_skill_matcher_agent(llm)
    evaluator = create_experience_evaluator_agent(llm)
    bias = create_bias_compliance_agent(llm)
    decision = create_hiring_recommendation_agent(llm)

    agents = [parser, matcher, evaluator, bias, decision]

    # Inputs
    resume_text = """John Doe, Python Developer with 3 years experience in Django, REST APIs, PostgreSQL, AWS."""
    job_description = """Looking for Python developer with Django, APIs, cloud and DB experience."""

    # Create tasks (IMPORTANT: ordered pipeline)
    parse_task = create_parse_resume_task(parser, resume_text)

    skill_task = create_match_skills_task(matcher, job_description)

    exp_task = create_evaluate_experience_task(evaluator)

    bias_task = create_bias_check_task(bias)

    decision_task = create_hiring_decision_task(decision)

    tasks = [parse_task, skill_task, exp_task, bias_task, decision_task]

    # Create crew
    crew = create_hiring_crew(agents, tasks)

    print("🚀 Running hiring evaluation...\n")

    result = crew.kickoff()

    print("✅ FINAL OUTPUT:\n")
    print(result)


if __name__ == "__main__":
    main()