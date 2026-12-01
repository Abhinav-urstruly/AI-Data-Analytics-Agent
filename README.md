# AI Data Analytics Agent

Ask questions about cricket data in plain English and turn them into SQLite queries, CSV results, and concise AI-generated insights.

The project combines a Gemini-powered query generator with a local data-preparation workflow. You provide the data and API key; the agent prepares a query, runs the project's SQL checks, executes it against a local SQLite database, and can summarize the result.

## What it does

- Cleans CSV data and loads it into SQLite.
- Profiles columns and builds schema, relationship, and business-dictionary metadata.
- Uses Google Gemini to draft SQLite queries from natural-language questions.
- Writes query results to CSV and asks Gemini to summarize the latest result.

Example questions:

- Who scored the most runs?
- Which city hosted the most matches?
- Which bowler dismissed the most players?

## Getting started

### 1. Requirements

- Python 3.10 or newer
- A Google Gemini API key
- The cricket CSV data you are authorized to use

### 2. Install

From the project root, create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### 3. Configure the API key

Set the key for the current PowerShell session:

```powershell
$env:GEMINI_API_KEY = "your-key"
```

`.env.example` documents the required variable. The application reads the key from the process environment; it does not load `.env` files automatically. Never commit a real key.

### 4. Prepare local data

The raw and cleaned datasets and SQLite database are intentionally not included in this repository. Put the CSV files under `raw_data/`, then run:

```powershell
python scripts/data_cleaner.py
python scripts/database_loader.py
```

The cleaner writes processed CSVs to `cleaned_data/`; the loader builds `databases/agent_database.db`. The analytics scripts and metadata expect the cricket tables represented in the tracked schema and metadata files. Obtain source data separately and follow its applicable license and attribution requirements.

### 5. Start the agent

Run from the project root:

```powershell
python scripts/agent_controller.py
```

Choose **Ask Analytics Question** and enter a question. Query results and insight reports are written under `output/`.

## How the workflow fits together

```text
CSV files in raw_data/
        |
        v
scripts/data_cleaner.py -> cleaned_data/
        |
        v
scripts/database_loader.py -> databases/agent_database.db
        |
        v
scripts/ai_sql_generator.py -> SQL check -> query result CSV
        |
        v
scripts/insight_generator.py -> insight_report.txt
```

Run the schema, profiling, relationship, and metadata-builder scripts in `scripts/` when you need to refresh their corresponding files in `schemas/` or `metadata/`.

## Project structure

| Path | Purpose |
| --- | --- |
| `scripts/` | Data preparation, schema discovery, SQL generation/validation, and insight generation |
| `schemas/` | Table and column schema descriptions |
| `metadata/` | Data profile, relationships, model, join plan, and business dictionary |
| `raw_data/` | Local source CSVs; not tracked |
| `cleaned_data/` | Locally generated cleaned CSVs; not tracked |
| `databases/` | Locally generated SQLite database; not tracked |
| `output/` | Query results and insight reports; not tracked |

## Important notes

- The SQL validator is a lightweight project check, not a security boundary or a substitute for reviewing generated SQL.
- Gemini requests send the prompt and query-result data to Google's API. Do not use data you are not allowed to share with that service.
- Data files, local databases, logs, generated output, Python virtual environments, and credentials are excluded by `.gitignore` to keep the repository smaller and safer.
- The project is an evolving prototype; review queries and results before relying on them.
