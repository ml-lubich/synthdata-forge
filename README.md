# SynthData Forge

CrewAI multi-agent pipeline that **designs, generates, audits, and reports on synthetic ML training datasets** — powered by [MiniMax](https://www.minimaxi.com/).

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

## Tech Stack

- **CrewAI** — multi-agent orchestration
- **MiniMax** — LLM backbone (via OpenAI-compatible API)
- **pandas** — data manipulation & statistics
- **Rich** — terminal output
- **scikit-learn** — statistical utilities

## License

MIT
