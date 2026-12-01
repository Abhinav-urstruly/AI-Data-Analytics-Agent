# AI Data Analytics Agent Architecture

## System Flow

Raw Data
↓
Data Cleaning
↓
Cleaned Data
↓
SQLite Database
↓
Gemini SQL Generator
↓
SQL Validator
↓
Query Execution
↓
CSV Result Generation
↓
Insight Generator

## Components

### Data Cleaner

Purpose:

- Remove duplicates
- Handle missing values
- Standardize data

Script:

```text
scripts/data_cleaner.py
```

### Database Loader

Purpose:

- Load cleaned CSV files into SQLite

Script:

```text
scripts/database_loader.py
```

### AI SQL Generator

Purpose:

- Convert natural language into SQL using Gemini

Script:

```text
scripts/ai_sql_generator.py
```

### SQL Validator

Purpose:

- Prevent unsafe SQL execution

Script:

```text
scripts/sql_validator.py
```

### Insight Generator

Purpose:

- Generate business insights from query results

Script:

```text
scripts/insight_generator.py
```
