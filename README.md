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
- [Quick start](#quick-start)
- [CLI options](#cli-options)
- [Project layout](#project-layout)
- [Testing](#testing)
- [Tech stack](#tech-stack)
- [License](#license)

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
