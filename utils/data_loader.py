import pandas as pd
import streamlit as st

@st.cache_data
def load_jobs():
    return pd.read_csv("data/descriptions.csv")

@st.cache_data
def load_salaries():
    return pd.read_csv("data/job_salaries.csv")