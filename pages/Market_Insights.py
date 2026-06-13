import streamlit as st
import plotly.express as px
from utils.data_loader import (
    load_jobs,
    load_salaries
)

st.title("📈 Market Insights")

jobs = load_jobs()
salary = load_salaries()

top_roles = (
    salary.groupby("job_title")
    ["salary_in_usd"]
    .mean()
    .sort_values(
        ascending=False
    )
    .head(10)
    .reset_index()
)

fig = px.bar(
    top_roles,
    x="salary_in_usd",
    y="job_title",
    orientation="h",
    title="Top Paying Roles"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

top_locations = (
    salary["company_location"]
    .value_counts()
    .head(10)
    .reset_index()
)

top_locations.columns = [
    "Country",
    "Jobs"
]

fig2 = px.pie(
    top_locations,
    names="Country",
    values="Jobs",
    title="Top Hiring Countries"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.divider()

st.info(
    f"""
    Highest Paying Role:
    {top_roles.iloc[0]['job_title']}

    Average Salary:
    ${int(salary['salary_in_usd'].mean()):,}

    Total Companies:
    {salary['company_location'].nunique()}
    """
)