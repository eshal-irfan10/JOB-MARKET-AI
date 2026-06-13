import pandas as pd
import joblib

from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.feature_extraction.text import TfidfVectorizer

salary_df = pd.read_csv("data/job_salaries.csv")
jobs_df = pd.read_csv("data/descriptions.csv")

encoders = {}

for col in [
    "experience_level",
    "employment_type",
    "company_size"
]:
    le = LabelEncoder()
    salary_df[col] = le.fit_transform(salary_df[col])
    encoders[col] = le

X = salary_df[
    [
        "experience_level",
        "employment_type",
        "company_size",
        "remote_ratio"
    ]
]

y = salary_df["salary_in_usd"]

model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

model.fit(X, y)

joblib.dump(
    model,
    "models/salary_model.pkl"
)

joblib.dump(
    encoders,
    "models/encoder.pkl"
)

jobs_df["jobdescription"] = jobs_df[
    "jobdescription"
].fillna("")

vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=5000
)

vectorizer.fit(
    jobs_df["jobdescription"]
)

joblib.dump(
    vectorizer,
    "models/tfidf_vectorizer.pkl"
)

print("All models saved successfully!")