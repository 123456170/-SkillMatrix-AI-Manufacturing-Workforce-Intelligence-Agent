import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(
    page_title="SkillMatrix AI",
    page_icon="🏭",
    layout="wide"
)

st.title("🏭 SkillMatrix AI")
st.subheader("Manufacturing Workforce Intelligence Agent")

st.markdown("""
Optimize workforce deployment, identify competency gaps,
recommend training programs, and improve labor flexibility.
""")

# ---------------------------------
# Sample Workforce Data
# ---------------------------------

workers = pd.DataFrame({
    "Worker": [
        "Ahmed",
        "Sara",
        "Ali",
        "Fatima",
        "Usman",
        "Hassan"
    ],
    "Assembly": [4,3,2,4,3,2],
    "CNC": [3,4,2,2,4,3],
    "Packaging": [4,2,4,3,2,4],
    "Quality Inspection": [2,4,3,2,3,4],
    "Forklift Certification": [
        "Valid",
        "Expired",
        "Valid",
        "Valid",
        "Expired",
        "Valid"
    ]
})

tasks = pd.DataFrame({
    "Task": [
        "Assembly",
        "CNC",
        "Packaging",
        "Quality Inspection"
    ],
    "Minimum Level": [3,3,2,3],
    "Preferred Level": [4,4,3,4]
})

# ---------------------------------
# Sidebar
# ---------------------------------

st.sidebar.header("Production Inputs")

production_increase = st.sidebar.slider(
    "Production Ramp-Up %",
    0,
    100,
    30
)

shift_name = st.sidebar.selectbox(
    "Shift",
    ["Morning", "Evening", "Night"]
)

# ---------------------------------
# STEP 1
# Skills Inventory
# ---------------------------------

st.header("1️⃣ Workforce Skills Inventory")

st.dataframe(workers, use_container_width=True)

# ---------------------------------
# STEP 2
# Task Demand Profiling
# ---------------------------------

st.header("2️⃣ Task Demand Profiling")

st.dataframe(tasks, use_container_width=True)

# ---------------------------------
# STEP 3
# Coverage Calculation
# ---------------------------------

coverage = []

for _, task in tasks.iterrows():

    qualified = workers[
        workers[task["Task"]] >= task["Minimum Level"]
    ]

    coverage.append(
        {
            "Task": task["Task"],
            "Qualified Workers": len(qualified)
        }
    )

coverage_df = pd.DataFrame(coverage)

adequate = len(
    coverage_df[
        coverage_df["Qualified Workers"] >= 3
    ]
)

score = round(
    (adequate / len(tasks)) * 100,
    1
)

st.header("3️⃣ Workforce Skills Coverage Score")

st.metric(
    "Coverage Score",
    f"{score}%"
)

fig = px.bar(
    coverage_df,
    x="Task",
    y="Qualified Workers",
    title="Qualified Worker Coverage by Task"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ---------------------------------
# STEP 4
# Critical Gap Analysis
# ---------------------------------

st.header("4️⃣ Critical Skill Gaps")

gaps = []

for _, row in coverage_df.iterrows():

    if row["Qualified Workers"] <= 2:
        risk = "High"
    elif row["Qualified Workers"] == 3:
        risk = "Medium"
    else:
        risk = "Low"

    gaps.append({
        "Task": row["Task"],
        "Qualified Workers": row["Qualified Workers"],
        "Risk Level": risk
    })

gaps_df = pd.DataFrame(gaps)

st.dataframe(
    gaps_df.sort_values(
        by="Qualified Workers"
    ),
    use_container_width=True
)

# ---------------------------------
# STEP 5
# Recommended Shift Assignment
# ---------------------------------

st.header("5️⃣ Recommended Shift Assignment")

assignment = []

for _, task in tasks.iterrows():

    best_worker = workers.sort_values(
        by=task["Task"],
        ascending=False
    ).iloc[0]

    assignment.append({
        "Task": task["Task"],
        "Assigned Worker": best_worker["Worker"],
        "Skill Level": best_worker[task["Task"]]
    })

assignment_df = pd.DataFrame(assignment)

st.dataframe(
    assignment_df,
    use_container_width=True
)

# ---------------------------------
# STEP 6
# Training Recommendations
# ---------------------------------

st.header("6️⃣ Training Priority List")

training = []

for _, task in tasks.iterrows():

    trainees = workers[
        workers[task["Task"]] == 2
    ]

    for _, worker in trainees.iterrows():

        training.append({
            "Worker": worker["Worker"],
            "Skill Gap": task["Task"],
            "Risk Level": "Medium",
            "Recommended Method": "OJT + Simulation",
            "Estimated Time":
            "4-6 Weeks"
        })

training_df = pd.DataFrame(training)

if not training_df.empty:
    st.dataframe(
        training_df,
        use_container_width=True
    )
else:
    st.success("No major training gaps detected.")

# ---------------------------------
# STEP 7
# Performance & Skills Linkage
# ---------------------------------

st.header("7️⃣ Performance-Skills Linkage")

performance = pd.DataFrame({
    "Worker":
    workers["Worker"],
    "Quality Score":
    np.random.randint(85,100,len(workers)),
    "Cycle Time":
    np.random.randint(60,120,len(workers))
})

st.dataframe(
    performance,
    use_container_width=True
)

fig2 = px.scatter(
    performance,
    x="Cycle Time",
    y="Quality Score",
    text="Worker",
    title="Quality vs Cycle Time"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# ---------------------------------
# STEP 8
# Labor Flexibility Modeling
# ---------------------------------

st.header("8️⃣ Labor Flexibility Headroom")

current_capacity = 100

future_capacity = current_capacity + production_increase

qualified_pool = coverage_df[
    "Qualified Workers"
].mean()

headroom = round(
    qualified_pool * 10,
    1
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Current Capacity",
        f"{current_capacity}%"
    )

with col2:
    st.metric(
        "Required Capacity",
        f"{future_capacity}%"
    )

with col3:
    st.metric(
        "Flexibility Headroom",
        f"{headroom}%"
    )

if production_increase > 30:
    st.warning(
        """
        Production ramp-up may create bottlenecks
        in CNC and Quality Inspection.
        Consider cross-training additional operators.
        """
    )
else:
    st.success(
        """
        Current workforce can absorb projected demand
        with minor scheduling adjustments.
        """
    )

# ---------------------------------
# Executive Summary
# ---------------------------------

st.header("📊 Executive Workforce Intelligence Summary")

st.markdown(f"""
### Workforce Skills Coverage Score
**{score}%**

### Critical Skill Gaps
Tasks with fewer qualified workers should be prioritized for succession planning.

### Recommended Shift Assignment
Highest-skilled workers assigned to critical operations.

### Training Priorities
Focus on Level-2 workers to increase operational resilience.

### Skills Development Progress
Track certifications, OJT completion, and competency validation monthly.

### Labor Flexibility Headroom
Estimated capability to absorb a **{production_increase}%** production increase.
""")

st.info(
    "SkillMatrix AI supports workforce development by aligning people, skills, and production goals."
)