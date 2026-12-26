# resume-matcher-ai

Seeded synthetic data for a resume and job matching project. Runs on a normal laptop CPU with no API keys.

## Setup (Windows PowerShell, Python 3.10)

1. Clone the repository:

   ```powershell
   git clone https://github.com/unvariablehuman/resume-matcher-ai.git
   cd resume-matcher-ai
   ```

2. Install the pinned dependencies:

   ```powershell
   python -m venv .venv
   .venv\Scripts\python -m pip install -r requirements.txt
   ```

3. Generate the data and run the tests:

   ```powershell
   .venv\Scripts\python src/matcher/data_gen.py
   .venv\Scripts\python -m pytest
   ```

On macOS or Linux, use `.venv/bin/python` instead of `.venv\Scripts\python`.

## Data

Files are written to `data/synthetic/` with seed 42:

- `candidates.jsonl`: 300 candidates, including messy skill names and fresh graduates
- `jobs.jsonl`: 60 job postings
- `outcomes.jsonl`: 1,200 application outcomes from January to June 2026