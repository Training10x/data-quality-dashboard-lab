# Data Quality Dashboard Lab

A local Pandas and Streamlit starter for five focused Training10x development tasks. The raw and prepared datasets are bundled, allowing pipeline and dashboard tasks to remain independent.

## Quick start

```bash
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
pytest -q
streamlit run app.py
```

macOS/Linux activation: `source .venv/bin/activate`.

No database, notebook service, cloud account, API key or uploaded file is needed. Read [START_HERE.md](START_HERE.md) before your assigned task.

| ID | Task | Expected effort |
|---|---|---:|
| DEV-DATA-01 | Course-progress cleaning pipeline | 3 hours |
| DEV-DATA-02 | Data-quality JSON report | 2.5 hours |
| DEV-DATA-03 | Reusable summary metrics | 2.5 hours |
| DEV-DATA-04 | Interactive dashboard filters | 3 hours |
| DEV-DATA-05 | Completion chart and CSV export | 3 hours |
