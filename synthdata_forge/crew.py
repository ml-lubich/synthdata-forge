"""SynthData Forge crew — assembles agents, tasks, and runs the pipeline."""

from crewai import Crew, LLM, Process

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


def build_llm(api_key: str, model: str, base_url: str) -> LLM:
    return LLM(
        model=f"openai/{model}",
        api_key=api_key,
        base_url=base_url,
    )


def run_pipeline(
    api_key: str,
    model: str = "MiniMax-Text-01",
    base_url: str = "https://api.minimaxi.chat/v1",
    domain: str = "e-commerce customer churn",
    num_columns: int = 8,
    num_rows: int = 50,
) -> str:
    """Run the full SynthData Forge pipeline and return the final report."""
    llm = build_llm(api_key, model, base_url)

    # --- agents ---
    architect = create_architect_agent(llm)
    generator = create_generator_agent(llm)
    auditor = create_auditor_agent(llm)
    reporter = create_reporter_agent(llm)

    # --- tasks (sequential chain) ---
    design = create_design_task(architect, domain, num_columns)
    generate = create_generate_task(generator, num_rows, design)
    audit = create_audit_task(auditor, design, generate)
    report = create_report_task(reporter, design, generate, audit)

    crew = Crew(
        agents=[architect, generator, auditor, reporter],
        tasks=[design, generate, audit, report],
        process=Process.sequential,
        verbose=True,
    )

    result = crew.kickoff()
    return str(result)
