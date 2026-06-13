import streamlit as st
from utils.resume_parser import extract_skills

st.title("📄 Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload Resume (.txt)",
    type=["txt"]
)

if uploaded_file:

    resume_text = uploaded_file.read().decode()

    skills = extract_skills(
        resume_text
    )

    st.subheader(
        "Detected Skills"
    )

    if skills:

        for skill in skills:
            st.success(skill)

    else:
        st.warning(
            "No known skills found"
        )