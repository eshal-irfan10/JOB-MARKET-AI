import re

def extract_skills(text):

    skills = [
        "python",
        "sql",
        "excel",
        "machine learning",
        "deep learning",
        "power bi",
        "tableau",
        "pandas",
        "numpy",
        "tensorflow"
    ]

    found = []

    text = text.lower()

    for skill in skills:

        if skill in text:
            found.append(skill)

    return found