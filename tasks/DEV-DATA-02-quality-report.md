# DEV-DATA-02 — Data-quality JSON report

**Difficulty:** Beginner · **Expected effort:** 2.5 hours

Implement `build_quality_report` for any DataFrame that contains the required columns.

## Allowed files

- `src/quality.py`
- New `tests/test_quality.py`

## Acceptance criteria

- Return only JSON-serializable Python values.
- Include row count, exact duplicate count and missing count per required column.
- Include invalid numeric progress count and out-of-range progress count.
- Do not modify the input DataFrame.
- Empty data returns zero counts without an exception.
- Tests verify values and `json.dumps(report)`; `pytest -q` passes.
