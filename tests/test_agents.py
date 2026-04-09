"""Smoke tests — verify agents and tasks can be instantiated."""

from crewai import LLM

from synthdata_forge.agents import (
    create_architect_agent,
    create_auditor_agent,
    create_generator_agent,
    create_reporter_agent,
)
from synthdata_forge.tasks import (
    create_audit_task,
    create_design_task,
    create_generate_task,
    create_report_task,
)


def _make_llm():
    """Create a real LLM object pointing at MiniMax (won't call the API in these tests)."""
    return LLM(
        model="openai/MiniMax-Text-01",
        api_key="test-key",
        base_url="http://localhost:1",
    )


def test_create_all_agents():
    llm = _make_llm()
    agents = [
        create_architect_agent(llm),
        create_generator_agent(llm),
        create_auditor_agent(llm),
        create_reporter_agent(llm),
    ]
    roles = {a.role for a in agents}
    assert len(roles) == 4


def test_create_all_tasks():
    llm = _make_llm()
    architect = create_architect_agent(llm)
    generator = create_generator_agent(llm)
    auditor = create_auditor_agent(llm)
    reporter = create_reporter_agent(llm)

    design = create_design_task(architect, "test-domain", 5)
    generate = create_generate_task(generator, 10, design)
    audit = create_audit_task(auditor, design, generate)
    report = create_report_task(reporter, design, generate, audit)

    assert report is not None
