# DEV-DATA-04 — Interactive dashboard filters

**Difficulty:** Beginner · **Expected effort:** 3 hours

Add course and status filters to the Streamlit sidebar and apply them to metrics and the table.

## Allowed files

- `app.py`
- New pure helpers in `src/dashboard.py`
- New `tests/test_dashboard.py`

## Acceptance criteria

- Course and status each include an All option.
- Options come from data and are sorted.
- Filters combine and update all three metrics plus the table.
- Zero results show a friendly message and no exception.
- Filtering logic is a pure tested function outside Streamlit UI code.
- Attach a screenshot and ensure `pytest -q` passes.
