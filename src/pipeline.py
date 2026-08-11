from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = [
    "learner_id",
    "learner_name",
    "course",
    "status",
    "progress_percent",
    "hours_spent",
]


def load_csv(path: str | Path) -> pd.DataFrame:
    """Load a CSV and fail clearly when required columns are missing."""
    frame = pd.read_csv(path)
    missing = [column for column in REQUIRED_COLUMNS if column not in frame.columns]
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")
    return frame


def clean_course_progress(frame: pd.DataFrame) -> pd.DataFrame:
    """DEV-DATA-01 implements the documented cleaning rules."""
    raise NotImplementedError("Complete DEV-DATA-01 to clean the dataset")


def save_clean_data(frame: pd.DataFrame, path: str | Path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, index=False)
