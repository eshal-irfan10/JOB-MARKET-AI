import streamlit as st
import pandas as pd
from utils.salary_model import (
    load_model,
    load_encoder
)

st.title("💰 Salary Predictor")

model = load_model()
encoder = load_encoder()

experience = st.selectbox(
    "Experience Level",
    encoder["experience_level"].classes_
)

employment = st.selectbox(
    "Employment Type",
    encoder["employment_type"].classes_
)

company_size = st.selectbox(
    "Company Size",
    encoder["company_size"].classes_
)

remote = st.slider(
    "Remote Ratio",
    0,
    100,
    50
)

if st.button("Predict Salary"):

    data = pd.DataFrame({
        "experience_level":[
            encoder["experience_level"]
            .transform([experience])[0]
        ],
        "employment_type":[
            encoder["employment_type"]
            .transform([employment])[0]
        ],
        "company_size":[
            encoder["company_size"]
            .transform([company_size])[0]
        ],
        "remote_ratio":[remote]
    })

    prediction = model.predict(data)[0]

    st.success(
        f"Estimated Salary: ${prediction:,.0f}"
    )