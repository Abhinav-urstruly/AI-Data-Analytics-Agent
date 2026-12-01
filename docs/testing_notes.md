# Testing Notes

## Dynamic Data Validation Test

Objective:

Verify that analytics results change when source data changes.

### Scenario

1. Modify a CSV file in:

```text
raw_data/
```

2. Run:

```bash
python scripts/data_cleaner.py
```

3. Run:

```bash
python scripts/database_loader.py
```

4. Run:

```bash
python scripts/data_profiler.py
```

5. Run:

```bash
python scripts/agent_controller.py
```

### Expected Result

Analytics results should reflect updated source data.

Example:

Question:

```text
Which city hosted the most matches?
```

If new records are added, the rankings should change accordingly.

## SQL Modification Test

1. Ask a question
2. Choose:

```text
Y
```

for SQL modification 3. Edit LIMIT clause 4. Verify returned records increase/decrease

Expected:

Custom SQL executes successfully.
