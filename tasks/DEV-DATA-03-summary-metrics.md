# DEV-DATA-03 — Reusable summary metrics

**Difficulty:** Beginner · **Expected effort:** 2.5 hours

Implement `calculate_summary` using clean course-progress data.

## Allowed files

- `src/metrics.py`
- New `tests/test_metrics.py`

## Acceptance criteria

- Return total learners, completed learners, average progress and total hours.
- Include course counts sorted by course name.
- Round average progress and total hours to one decimal place.
- Do not mutate input data.
- Empty data returns documented zero values.
- Tests cover seeded and empty data; `pytest -q` passes.
