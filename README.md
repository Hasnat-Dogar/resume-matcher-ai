
# Resume Matcher AI

A Python-based AI engineering project that will develop a system
to match candidate resumes with job requirements.

## Project Structure

```text
resume-matcher-ai/
├── src/
│   └── matcher/
│       ├── __init__.py
│       ├── data_gen.py
│       ├── taxonomy/
│       ├── ranking/
│       ├── safety/
│       └── api/
├── tests/
│   └── test_data_gen.py
├── data/
│   └── synthetic/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup (macOS)

### 1. Create and activate virtual environment

```bash
python3.13 -m venv ml_env
source ml_env/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Generate synthetic datasets

```bash
python src/matcher/data_gen.py
```

The generator uses seed 42 by default and creates:

- 300 synthetic candidates
- 60 job postings
- 1,200 application outcomes

Output files are saved in `data/synthetic/` as JSONL files.

## Run Tests

```bash
PYTHONPATH=src python -m pytest -v
```

Tests verify:
- Dataset reproducibility.
- Required dataset counts.
- Valid candidate and job references.
- Byte-identical JSONL output across repeated runs.

## Reproducibility

The generator uses a fixed random seed.
Running it with the same seed produces identical synthetic data.

## Dependencies

Dependencies and their exact versions are pinned in `requirements.txt`.

## Security

Never commit real API keys, passwords, or private credentials.
The `.env.example` file contains example configuration only.
