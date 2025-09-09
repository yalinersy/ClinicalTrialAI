import streamlit as st
import pandas as pd
import altair as alt
import json
from database import init_db, add_patient, get_patients

# Initialize DB
init_db()

st.title("📊 Clinical Trial Dashboard")

# ---------------------------
# Form to add new patient
# ---------------------------
with st.form("add_patient_form"):
    name = st.text_input("Patient Name")
    age = st.number_input("Age", min_value=0, max_value=120, step=1)
    adverse_event = st.checkbox("Adverse Event?")
    submitted = st.form_submit_button("Add Patient")
    if submitted and name:
        add_patient(name, age, adverse_event)
        st.success(f"✅ Patient {name} added successfully!")

# ---------------------------
# Fetch patients from DB
# ---------------------------
patients = get_patients()

if patients:
    df = pd.DataFrame(patients, columns=["ID", "Name", "Age", "Adverse Event"])
    st.subheader("👥 Patient Records")
    st.dataframe(df)

    # Summary stats
    total_patients = len(df)
    adverse_count = df["Adverse Event"].sum()

    st.metric("Total Patients", total_patients)
    st.metric("Adverse Events", adverse_count)

    # ---------------------------
    # Chart 1: Age distribution
    # ---------------------------
    st.subheader("📊 Age Distribution of Patients")
    age_chart = alt.Chart(df).mark_bar().encode(
        x="Age:Q",
        y="count()",
        color="Adverse Event:N"
    )
    st.altair_chart(age_chart, use_container_width=True)

    # ---------------------------
    # Chart 2: Adverse Event Breakdown
    # ---------------------------
    st.subheader("⚠️ Adverse Event Breakdown")
    event_chart = alt.Chart(df).mark_arc(innerRadius=50).encode(
        theta="count()",
        color="Adverse Event:N",
        tooltip=["Adverse Event", "count()"]
    )
    st.altair_chart(event_chart, use_container_width=True)

    # ---------------------------
    # Download Patient Data
    # ---------------------------
    st.subheader("📥 Export Data")
    st.download_button(
        label="Download Patient Data (CSV)",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="patients.csv",
        mime="text/csv",
    )

else:
    st.info("No patients yet. Please add some above.")

# ---------------------------
# Integrate Orchestrator Report
# ---------------------------
st.subheader("📄 Trial Orchestrator Report")
try:
    with open("report.json", "r") as f:
        report_data = json.load(f)
        st.json(report_data)
except FileNotFoundError:
    st.warning("No trial report found. Run the orchestrator first to generate it.")
