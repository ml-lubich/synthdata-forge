"""Data Architect agent — designs synthetic dataset schemas."""

from crewai import Agent, LLM


def create_architect_agent(llm: LLM) -> Agent:
    return Agent(
        role="Data Architect",
        goal=(
            "Design a detailed schema for a synthetic dataset that can be used "
            "to train machine-learning models. The schema must specify column "
            "names, data types, value distributions, inter-column correlations, "
            "and any domain constraints."
        ),
        backstory=(
            "You are an expert data engineer who has designed hundreds of "
            "production ML feature stores. You understand statistical "
            "distributions, feature engineering best-practices, and the pitfalls "
            "of synthetic data (label leakage, distribution shift, class "
            "imbalance). You always output schemas as structured JSON."
        ),
        llm=llm,
        verbose=True,
    )
