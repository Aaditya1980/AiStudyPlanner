import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="AI Study Planner", layout="wide")

# ---------- Header ----------
st.title("📚 AI Study Planner")
st.write("Plan smarter. Study better.")

# ---------- Sidebar Settings ----------
st.sidebar.title("⚙️ Planner Settings")

days = st.sidebar.slider("Days until exam", 1, 30, 7)
hours_per_day = st.sidebar.slider("Study hours per day", 1, 12, 5)

# ---------- Subject Input ----------
st.sidebar.subheader("📚 Add Subjects")

if "subjects" not in st.session_state:
    st.session_state.subjects = []

new_subject = st.sidebar.text_input("Enter subject name")

if st.sidebar.button("Add Subject"):

    if new_subject and new_subject not in st.session_state.subjects:
        st.session_state.subjects.append(new_subject)

subject_list = st.session_state.subjects

st.sidebar.write("### Current Subjects")

for s in subject_list:
    st.sidebar.write("•", s)

# ---------- Difficulty Selection ----------
difficulty_levels = {}

if subject_list:
    st.sidebar.subheader("Difficulty")

for subject in subject_list:

    difficulty_levels[subject] = st.sidebar.selectbox(
        subject,
        ["Hard", "Medium", "Easy"],
        key=subject
    )

# ---------- Study Plan Algorithm ----------
def weight(level):
    return {"Hard":3, "Medium":2, "Easy":1}[level]


def generate_plan():

    weights = [weight(difficulty_levels[s]) for s in subject_list]
    total = sum(weights)

    data = []

    for day in range(days):

        schedule = {}

        for s in subject_list:

            h = (weight(difficulty_levels[s]) / total) * hours_per_day

            schedule[s] = round(h, 2)

        data.append(schedule)

    df = pd.DataFrame(data)

    df.index = [f"Day {i+1}" for i in range(days)]

    return df


if "plan" not in st.session_state:
    st.session_state.plan = None

# ---------- Generate Plan ----------
if st.button("🚀 Generate Study Plan"):

    if len(subject_list) == 0:
        st.warning("Please add at least one subject")
    else:
        st.session_state.plan = generate_plan()

# ---------- Dashboard ----------
if st.session_state.plan is not None:

    df = st.session_state.plan

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Subjects", len(subject_list))

    with col2:
        st.metric("Total Days", days)

    with col3:
        st.metric("Hours / Day", hours_per_day)

    st.divider()

    # ---------- Study Schedule ----------
    st.subheader("📅 Study Schedule")

    st.dataframe(df, use_container_width=True)

    # ---------- Progress Tracker ----------
    st.subheader("✅ Progress Tracker")

    total_tasks = len(df.index) * len(subject_list)

    completed = 0

    for day in df.index:

        with st.expander(f"Tasks for {day}"):

            for sub in subject_list:

                checked = st.checkbox(
                    f"{sub} — {df.loc[day, sub]} hrs",
                    key=f"{day}_{sub}"
                )

                if checked:
                    completed += 1

    progress = completed / total_tasks if total_tasks > 0 else 0

    st.progress(progress)

    st.write(f"### Progress: {int(progress*100)}% Complete")

    # ---------- Pie Chart ----------
    st.subheader("📊 Study Progress Analytics")

    completed_tasks = completed
    remaining_tasks = total_tasks - completed

    progress_data = {
        "Status": ["Completed", "Remaining"],
        "Tasks": [completed_tasks, remaining_tasks]
    }

    fig = px.pie(
        values=progress_data["Tasks"],
        names=progress_data["Status"],
        title="Study Progress",
        hole=0.5
    )

    st.plotly_chart(fig, use_container_width=True)