# DEV-DATA-05 — Completion chart and CSV export

**Difficulty:** Beginner · **Expected effort:** 3 hours

Add a completion-status chart and download control using the currently visible rows.

## Allowed files

- `app.py`
- New pure helpers in `src/dashboard.py`
- New `tests/test_dashboard.py`

## Acceptance criteria

- Display a bar chart with one value per status.
- Status counts are derived from currently filtered rows.
- Chart has a clear heading and does not crash on empty data.
- Download button exports visible rows as UTF-8 CSV without the DataFrame index.
- Pure aggregation/export helpers have tests.
- Attach a screenshot and ensure `pytest -q` passes.
