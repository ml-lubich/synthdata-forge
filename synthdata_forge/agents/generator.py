"""Generator agent — produces synthetic data rows from a schema."""

from crewai import Agent, LLM


def create_generator_agent(llm: LLM) -> Agent:
    return Agent(
        role="Synthetic Data Generator",
        goal=(
            "Given a dataset schema, produce realistic synthetic data rows in "
            "CSV format. Respect every constraint in the schema: data types, "
            "value ranges, distributions, correlations, and class balance."
        ),
        backstory=(
            "You are a data scientist specialising in synthetic data generation. "
            "You understand how to sample from statistical distributions, inject "
            "realistic noise, and maintain referential integrity across columns. "
            "You output clean CSV with a header row."
        ),
        llm=llm,
        verbose=True,
    )
