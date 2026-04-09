"""Reporter agent — generates a final Markdown summary of the pipeline run."""

from crewai import Agent, LLM


def create_reporter_agent(llm: LLM) -> Agent:
    return Agent(
        role="Pipeline Reporter",
        goal=(
            "Compile the outputs of the Architect, Generator, and Auditor into "
            "a polished Markdown report. Include: the dataset schema, sample "
            "rows, quality audit results, and actionable recommendations for "
            "improving data quality in the next iteration."
        ),
        backstory=(
            "You are a technical writer embedded in an ML platform team. You "
            "turn raw pipeline artifacts into clear, executive-ready reports "
            "that both engineers and stakeholders can act on."
        ),
        llm=llm,
        verbose=True,
    )
