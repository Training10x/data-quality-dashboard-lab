# DEV-DATA-01 — Course-progress cleaning pipeline

**Difficulty:** Beginner · **Expected effort:** 3 hours

Implement `clean_course_progress` using the bundled raw CSV and documented rules.

## Allowed files

- `src/pipeline.py`
- New `tests/test_pipeline.py`

## Acceptance criteria

- Return a new DataFrame with `REQUIRED_COLUMNS` in order.
- Remove exact duplicates.
- Trim learner names, course names and status values.
- Convert progress/hours to numeric; discard invalid progress and progress outside 0–100.
- Discard rows missing learner ID or learner name.
- Fill missing status: 100 = Completed, 0 = Not Started, otherwise In Progress.
- Tests include the supplied dirty rows and an empty DataFrame; `pytest -q` passes.
