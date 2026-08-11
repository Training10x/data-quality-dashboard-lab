from pathlib import Path

from src.pipeline import REQUIRED_COLUMNS, load_csv


ROOT = Path(__file__).parents[1]


def test_raw_dataset_has_required_columns():
    frame = load_csv(ROOT / "data" / "raw_course_progress.csv")
    assert list(frame.columns) == REQUIRED_COLUMNS


def test_clean_sample_is_ready_for_dashboard_tasks():
    frame = load_csv(ROOT / "data" / "clean_course_progress.csv")
    assert not frame.empty
    assert frame["learner_id"].is_unique
    assert frame["progress_percent"].between(0, 100).all()
