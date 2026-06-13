import pandas as pd
import joblib
from sklearn.metrics.pairwise import cosine_similarity

vectorizer = joblib.load(
    "models/tfidf_vectorizer.pkl"
)

def recommend_jobs(text, jobs_df):

    tfidf_jobs = vectorizer.transform(
        jobs_df["jobdescription"].fillna("")
    )

    tfidf_input = vectorizer.transform(
        [text]
    )

    scores = cosine_similarity(
        tfidf_input,
        tfidf_jobs
    )[0]

    jobs_df["score"] = scores

    return jobs_df.sort_values(
        "score",
        ascending=False
    ).head(5)