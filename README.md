# SynthData Forge

CrewAI multi-agent pipeline that **designs, generates, audits, and reports on synthetic ML training datasets** — powered by [MiniMax](https://www.minimaxi.com/).

```mermaid
flowchart LR
    CLI{{"💻 CLI<br/><code>synthdata-forge</code>"}}
    A1["🏛 Data Architect<br/>JSON schema"]
    A2["🧪 Generator<br/>CSV rows"]
    A3["🔎 Auditor<br/>nulls · types · leakage"]
    A4["📝 Reporter<br/>Markdown report"]
    MINI(("🤖 MiniMax<br/>LLM"))
    OUT[/"📄 dataset.csv<br/>📊 report.md"/]

    CLI --> A1 --> A2 --> A3 --> A4 --> OUT
    A1 -. uses .-> MINI
    A2 -. uses .-> MINI
    A3 -. uses .-> MINI
    A4 -. uses .-> MINI

    classDef io fill:#0e1116,stroke:#2f81f7,stroke-width:1.5px,color:#e6edf3;
    classDef brain fill:#161b22,stroke:#d29922,stroke-width:1.5px,color:#e6edf3;
    classDef tool fill:#161b22,stroke:#3fb950,stroke-width:1.5px,color:#e6edf3;
    classDef out fill:#0e1116,stroke:#a371f7,stroke-width:1.5px,color:#e6edf3;
    class CLI brain;
    class MINI io;
    class A1,A2,A3,A4 tool;
    class OUT out;
```

## Table of contents

- [Architecture](#architecture)
- [Generation pipeline (algorithm)](#generation-pipeline-algorithm)
- [Audit sequence](#audit-sequence)
- [Quick start](#quick-start)
- [CLI options](#cli-options)
- [Project layout](#project-layout)
- [Testing](#testing)
- [Tech stack](#tech-stack)
- [License](#license)
- [🗺️ Repository map](#️-repository-map)
- [📊 Code composition](#-code-composition)

## Generation pipeline (algorithm)

```mermaid
flowchart LR
    A([synthdata-forge --domain X])
    B["Architect agent<br/>design JSON schema"]
    C["Generator agent<br/>produce CSV rows"]
    D["Auditor agent<br/>nulls / types / leakage"]
    E{"audit pass?"}
    F["Reporter agent<br/>compile report.md"]
    G["write dataset.csv<br/>+ report.md"]
    H["feedback to Generator<br/>regenerate failing rows"]
    Z([done])
    A --> B --> C --> D --> E
    E -- yes --> F --> G --> Z
    E -- no  --> H --> C
```

## Audit sequence

```mermaid
sequenceDiagram
    participant U as user
    participant CLI as synthdata-forge
    participant ARCH as Architect
    participant GEN as Generator
    participant AUD as Auditor
    participant REP as Reporter
    participant MM as MiniMax

    U->>CLI: --domain --rows --columns
    CLI->>ARCH: design schema
    ARCH->>MM: chat
    MM-->>ARCH: schema JSON
    CLI->>GEN: generate(schema)
    GEN->>MM: chat
    MM-->>GEN: CSV rows
    CLI->>AUD: validate(rows, schema)
    AUD->>MM: chat
    MM-->>AUD: findings
    CLI->>REP: report(findings)
    REP->>MM: chat
    MM-->>REP: markdown
    REP-->>U: dataset.csv + report.md
```

## Architecture

Four specialised CrewAI agents run in a sequential chain:

| Agent | Role |
|---|---|
| **Data Architect** | Designs a JSON schema (columns, types, distributions, constraints) |
| **Synthetic Data Generator** | Produces CSV rows that respect the schema |
| **Data Quality Auditor** | Validates the dataset (nulls, types, ranges, duplicates, leakage) |
| **Pipeline Reporter** | Compiles a polished Markdown report with recommendations |

## Quick Start

```bash
# clone
git clone https://github.com/ml-lubich/synthdata-forge.git
cd synthdata-forge

# install
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

# configure
cp .env.example .env
# add your MINIMAX_API_KEY to .env

# run
synthdata-forge --domain "healthcare readmission" --columns 10 --rows 100
```

## CLI Options

| Flag | Default | Description |
|---|---|---|
| `--domain` | `e-commerce customer churn` | Target ML domain |
| `--columns` | `8` | Number of dataset columns |
| `--rows` | `50` | Number of synthetic rows |
| `--model` | `MiniMax-Text-01` | MiniMax model |
| `--output` | stdout | Save report to file |

## Testing

```bash
pytest -v
```

## Project layout

```
synthdata_forge/
  cli.py                  # entrypoint: synthdata-forge
  agents/                 # architect · generator · auditor · reporter
  tasks/pipeline.py       # CrewAI sequential task wiring
  tools/                  # csv_stats · duplicate_checker
tests/                    # pytest suite
pyproject.toml            # package metadata + scripts
```

## Tech Stack

- **CrewAI** — multi-agent orchestration
- **MiniMax** — LLM backbone (via OpenAI-compatible API)
- **pandas** — data manipulation & statistics
- **Rich** — terminal output
- **scikit-learn** — statistical utilities

## License

MIT


## 🗺️ Repository map

Top-level layout of `synthdata-forge` rendered as a Mermaid mindmap (auto-generated from the on-disk tree).

```mermaid
mindmap
  root((synthdata-forge))
    synthdata_forge/
      __init__.py
      agents
      cli.py
      crew.py
      tasks
      tools
    synthdata_forge.egg-info/
      PKG-INFO
      SOURCES.txt
      dependency_links.txt
      entry_points.txt
      requires.txt
      top_level.txt
    tests/
      __init__.py
      test_agents.py
      test_tools.py
    files
      README.md
      pyproject.toml
      requirements.txt
```


## 📊 Code composition

File-type breakdown of source under this repo (skips `.git`, `node_modules`, build caches, lockfiles).

```mermaid
pie showData title File-type composition of synthdata-forge (25 files)
    "Python" : 16
    "Text" : 6
    "Other" : 1
    "TOML" : 1
    "Markdown" : 1
```
