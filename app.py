from pathlib import Path

import pandas as pd
import streamlit as st


DATA_PATH = Path(__file__).parent / "data" / "clean_course_progress.csv"

st.set_page_config(page_title="Course Pulse Lab", page_icon="◈", layout="wide")
st.markdown(
    """
    <style>
      .stApp { background: #f4f6fb; }
      [data-testid="stSidebar"] { background: #182033; }
      [data-testid="stSidebar"] * { color: #eef2ff; }
      .hero { padding: 1.6rem 1.8rem; border-radius: 22px; color: white;
              background: linear-gradient(120deg, #654fe3, #8b6ff4 55%, #39b9c7); }
      .hero h1 { margin: 0; font-size: 2.25rem; }
      .hero p { margin: .55rem 0 0; color: #e8e4ff; }
      .task-note { padding: 1rem; border: 1px solid #e2e6f0; border-radius: 14px; background: white; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.sidebar.title("◈ Course Pulse")
st.sidebar.caption("Training10x data lab")
st.sidebar.markdown("---")
st.sidebar.write("The dashboard uses a bundled clean CSV. No account or database is needed.")

st.markdown(
    '<div class="hero"><h1>Learner progress at a glance</h1><p>A calm, local dashboard for understanding course completion.</p></div>',
    unsafe_allow_html=True,
)
st.write("")

data = pd.read_csv(DATA_PATH)

metric_columns = st.columns(3)
metric_columns[0].metric("Learners", len(data))
metric_columns[1].metric("Average progress", f"{data['progress_percent'].mean():.0f}%")
metric_columns[2].metric("Completed", int((data["status"] == "Completed").sum()))

st.subheader("Course progress")
st.caption("Tasks DEV-DATA-04 and DEV-DATA-05 add interactive filters and a chart/export experience.")
st.dataframe(data, use_container_width=True, hide_index=True)

st.markdown(
    '<div class="task-note"><strong>Starter is ready.</strong><br/>Open your assigned file in the tasks folder and work only inside its allowed scope.</div>',
    unsafe_allow_html=True,
)
