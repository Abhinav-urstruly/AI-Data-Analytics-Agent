---
name: ai-data-analytics-agent
description: Work on this AI Data Analytics Agent project, including cricket data preparation, SQLite metadata, Gemini SQL generation, safe query execution, and insight reports.
---

# AI Data Analytics Agent Project Skill

Use this skill when modifying, debugging, extending, testing, or documenting this repository.

## Project Purpose

This project converts natural-language cricket questions into SQLite queries, executes them against a local database, exports CSV results, and generates a short Gemini-powered insight report.

The main workflow is:

```text
raw_data/ or supplied cricket CSV files
  -> scripts/data_cleaner.py
  -> cleaned_data/
  -> scripts/database_loader.py
  -> databases/agent_database.db
  -> scripts/ai_sql_generator.py
  -> scripts/sql_validator.py
  -> scripts/sql_executor.py
  -> output/query_result.csv
  -> scripts/insight_generator.py
  -> output/insight_report.txt
```

## Repository Layout

- `scripts/agent_controller.py`: Interactive entry point.
- `scripts/data_cleaner.py`: Cleans source CSV data and writes cleaned CSV files.
- `scripts/database_loader.py`: Loads cleaned CSV files into SQLite tables.
- `scripts/*_detector.py`, `scripts/*_builder.py`, `scripts/data_profiler.py`: Discover schemas, relationships, joins, data models, and business metadata.
- `scripts/ai_sql_generator.py`: Builds Gemini prompts and generates SQLite SQL.
- `scripts/nl_to_sql.py`: Natural-language-to-SQL support workflow.
- `scripts/sql_validator.py`: Rejects obvious dangerous SQL and checks that referenced tables exist.
- `scripts/sql_executor.py`: Executes a query and exports CSV output.
- `scripts/insight_generator.py`: Summarizes query results with Gemini.
- `scripts/gemini_config.py`: Loads the Gemini API key.
- `metadata/`: Generated data models and relationship/business metadata.
- `schemas/`: Table schemas used as reference metadata.
- `raw_data/`: Local source data. Usually excluded by Git.
- `cleaned_data/`: Generated cleaned CSV data. Excluded by Git.
- `databases/`: Generated SQLite databases. Excluded by Git.
- `output/`: Generated CSV reports and insight text. Excluded by Git.

## Setup and Commands

Use Python 3.10 or newer and the project virtual environment on Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Configure the Gemini key before running Gemini scripts:

```powershell
$env:GEMINI_API_KEY = "your-key"
# or create a .env file containing GEMINI_API_KEY=your-key
```

Prepare data and start the interactive agent:

```powershell
python scripts/data_cleaner.py
python scripts/database_loader.py
python scripts/agent_controller.py
```

Run scripts from the project root unless a script clearly requires a different working directory. Several scripts use root-relative paths such as `metadata/`, `databases/`, and `output/`.

## Implementation Rules

1. Preserve the existing flow:
   source data -> cleaned CSV -> SQLite -> SQL generation -> validation -> execution -> CSV -> insight.
2. Keep SQLite-specific SQL compatible with the local database.
3. Prefer cleaned tables such as `ball_by_ball_cleaned` and `match_info_cleaned` in prompts and examples.
4. Use `match_id` for table joins. Do not join `ball_by_ball.striker` or `ball_by_ball.bowler` to `people.identifier`; these columns already contain player names.
5. Treat `metadata/` and `schemas/` as generated/reference artifacts. Update the generating script and documentation when the underlying behavior changes.
6. Keep API keys and credentials in environment variables or `.env`. Never read, print, or commit real secrets.
7. Do not commit raw data, cleaned data, SQLite databases, virtual environments, logs, generated output, or credentials.
8. Never execute unreviewed generated SQL. Validation is a lightweight safeguard, not a security boundary.
9. Preserve `scripts/gemini_config.py` as the central API-key configuration point unless the project is intentionally redesigned.
10. Add or update focused tests/check scripts beside the relevant script when behavior changes.

## SQL and Data Safety

- Default to read-only operations: `SELECT`, `WITH`, `PRAGMA` only where appropriate.
- Reject or prevent destructive statements such as `DROP`, `DELETE`, `UPDATE`, `ALTER`, `TRUNCATE`, and `INSERT`.
- Validate table and column names against the actual SQLite database and metadata.
- Use parameterization for user-provided values where parameterized execution is implemented.
- Use `LIMIT` for potentially large ad hoc results, usually 10 rows unless the task requires otherwise.
- Verify generated SQL by inspecting the result shape and columns, not only whether the query ran.
- If a question is ambiguous, prefer explaining the assumption in code or output rather than silently selecting unrelated facts.

## Gemini Integration

- Import `API_KEY` from `scripts/gemini_config.py`.
- Keep model fallback behavior if a model becomes unavailable.
- Gemini prompts must provide the minimum required schema, metadata, join plan, and business context.
- SQL responses must contain SQL only, without Markdown or explanation.
- Insight responses should remain concise and emphasize the key result, an important observation, and a short summary.
- Handle model/API failures explicitly and preserve a useful fallback message.
- Be mindful that prompts and result data may be sent to Google's API. Do not send credentials or restricted data.

## Change Checklist

Before finishing a code change:

1. Run the smallest relevant script or validation command.
2. Check whether root-relative paths still resolve correctly.
3. Confirm no `.env`, API key, local database, raw data, or generated output was introduced.
4. Check that SQL remains read-only and table names exist.
5. Update `README.md`, `docs/`, or this file when setup or workflow behavior changes.
6. Report exact commands run and any remaining environment/data prerequisites.
