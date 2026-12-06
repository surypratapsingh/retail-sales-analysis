# Progress (newest first)

## 2026-12-06 Health pass
- Done: run_queries.py no longer creates an empty data/retail.db and stops with a clear message; Chart.js script has an SRI hash; owner name and personal link removed from dashboard footer. Tests added for each.
- Checked: no horizontal overflow at 375 px; no secrets; no personal names, emails or local paths left in tracked files.
- Tests: python -m unittest discover -s tests, 13 run (3 skipped without data/retail.db).
- Next: review and merge the branch. Nothing is deployed.
- Blockers: none.
