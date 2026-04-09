"""Task definitions for the SynthData Forge pipeline."""

from crewai import Agent, Task


def create_design_task(agent: Agent, domain: str, num_columns: int) -> Task:
    return Task(
        description=(
            f"Design a synthetic dataset schema for the **{domain}** domain.\n\n"
            f"Requirements:\n"
            f"- Exactly {num_columns} columns (features + 1 target label)\n"
            f"- For each column specify: name, dtype (int/float/str/bool/date), "
            f"  value range or categories, statistical distribution, and any "
            f"  inter-column dependencies\n"
            f"- Include at least one categorical, one numeric, and one boolean column\n"
            f"- Specify the target label column and its class balance\n\n"
            f"Output a JSON object with key 'columns' containing a list of column specs."
        ),
        expected_output="A JSON schema object describing every column in the dataset.",
        agent=agent,
    )


def create_generate_task(agent: Agent, num_rows: int, design_task: Task) -> Task:
    return Task(
        description=(
            f"Using the schema from the Data Architect, generate exactly "
            f"{num_rows} rows of synthetic data.\n\n"
            f"Rules:\n"
            f"- Output valid CSV with a header row\n"
            f"- Respect every constraint in the schema\n"
            f"- Inject realistic noise (small typos in categoricals are OK, "
            f"  but keep the noise rate under 2%%)\n"
            f"- No duplicate rows\n"
        ),
        expected_output=f"A CSV string with a header and {num_rows} data rows.",
        agent=agent,
        context=[design_task],
    )


def create_audit_task(agent: Agent, design_task: Task, generate_task: Task) -> Task:
    return Task(
        description=(
            "Audit the generated dataset against the original schema.\n\n"
            "Check for:\n"
            "1. Missing / null values — count per column\n"
            "2. Type mismatches — count per column\n"
            "3. Out-of-range values — count per column\n"
            "4. Class balance of target label (% per class)\n"
            "5. Duplicate rows\n"
            "6. Potential label leakage (high mutual-info between a feature and target)\n\n"
            "For each check, output PASS or FAIL with supporting numbers."
        ),
        expected_output="A structured quality report with pass/fail per check and counts.",
        agent=agent,
        context=[design_task, generate_task],
    )


def create_report_task(
    agent: Agent,
    design_task: Task,
    generate_task: Task,
    audit_task: Task,
) -> Task:
    return Task(
        description=(
            "Compile a polished Markdown report covering:\n"
            "1. **Schema Overview** — table of columns, types, constraints\n"
            "2. **Sample Data** — first 5 rows as a Markdown table\n"
            "3. **Quality Audit** — summary of pass/fail checks\n"
            "4. **Recommendations** — concrete next steps to improve quality\n"
        ),
        expected_output="A complete Markdown report ready for review.",
        agent=agent,
        context=[design_task, generate_task, audit_task],
    )
