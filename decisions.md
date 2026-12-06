# Decisions

## 2026-12-06 Stop run_queries.py when the database is missing
- Decision: The script exits with a message and never calls sqlite3.connect on a missing file.
- Context: sqlite3 silently creates an empty file, which made later database tests run and fail.
- Alternatives rejected: Create the database inside the script (needs the cleaning code, which lives in the notebook).
- Consequences: The runner now needs the notebook run first, as the README already says.
