import joblib

MODEL_PATH = "models/salary_model.pkl"
ENCODER_PATH = "models/encoder.pkl"


def load_model():
    return joblib.load(MODEL_PATH)


def load_encoder():
    return joblib.load(ENCODER_PATH)