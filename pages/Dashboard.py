import streamlit as st
import plotly.express as px
from utils.data_loader import load_jobs, load_salaries

st.title("📊 Job Market Dashboard")

jobs = load_jobs()
salary = load_salaries()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Jobs", len(jobs))
col2.metric("Companies", jobs["company"].nunique())
col3.metric("Job Titles", salary["job_title"].nunique())
col4.metric(
    "Avg Salary",
    f"${int(salary['salary_in_usd'].mean()):,}"
)

st.divider()

exp_salary = (
    salary.groupby("experience_level")["salary_in_usd"]
    .mean()
    .reset_index()
)

fig = px.bar(
    exp_salary,
    x="experience_level",
    y="salary_in_usd",
    title="Salary by Experience"
)

st.plotly_chart(fig, use_container_width=True)

remote = (
    salary.groupby("remote_ratio")["salary_in_usd"]
    .mean()
    .reset_index()
)

fig2 = px.line(
    remote,
    x="remote_ratio",
    y="salary_in_usd",
    markers=True,
    title="Remote Work vs Salary"
)

st.plotly_chart(fig2, use_container_width=True)