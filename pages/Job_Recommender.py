import streamlit as st
from utils.data_loader import load_jobs
from utils.recommender_engine import recommend_jobs

st.title("🎯 AI Job Recommender")

jobs = load_jobs()

skills = st.text_area(
    "Enter your skills"
)

if st.button("Find Jobs"):

    recommendations = recommend_jobs(
        skills,
        jobs
    )

    st.subheader("Recommended Jobs")

    for _, row in recommendations.iterrows():

        with st.expander(
            f"{row['jobtitle']} - {row['company']}"
        ):
            st.write(
                row["jobdescription"]
            )