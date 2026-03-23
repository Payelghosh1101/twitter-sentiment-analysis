import os
import joblib
from django.conf import settings

BASE = os.path.join(settings.BASE_DIR, "analyzer", "ml_model")  # <-- singular folder

models = {
    "Logistic Regression": joblib.load(os.path.join(BASE, "logistic_regression.pkl")),
}

vectorizer = joblib.load(os.path.join(BASE, "vectorizer.pkl"))

def predict_sentiment(text, model_name="Logistic Regression"):
    model = models[model_name]
    X = vectorizer.transform([text])
    return model.predict(X)[0]

def analyze_sentiment(text):
    # Use the already loaded model
    model = models["Logistic Regression"]
    X = vectorizer.transform([text])
    return model.predict(X)[0]
