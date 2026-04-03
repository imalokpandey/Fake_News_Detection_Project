import os
import joblib
import uvicorn
import re
import string
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# --- Configuration ---
MODEL_DIR = "model"
MODEL_PATH = os.path.join(MODEL_DIR, "fake_news_model.pkl")
VECTORIZER_PATH = os.path.join(MODEL_DIR, "tfidf_vectorizer.pkl")

# --- Initialize App ---
app = FastAPI(title="Fake News Detector API")

# --- Load Artifacts ---
try:
    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)
    print("Model and vectorizer loaded successfully.")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None
    vectorizer = None

# --- Data Models ---
class NewsRequest(BaseModel):
    text: str

class PredictionResponse(BaseModel):
    label: str
    confidence: float
    message: str

# --- Helper Functions ---
def clean_text(text):
    text = text.lower()
    text = re.sub(f"[{string.punctuation}]", "", text)
    text = re.sub(r"\d+", "", text)
    return text

# --- Endpoints ---
@app.get("/")
def home():
    return {"message": "Fake News Detection API is running"}

@app.post("/predict", response_model=PredictionResponse)
def predict_news(request: NewsRequest):
    if not model or not vectorizer:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    cleaned_input = clean_text(request.text)
    vectorized_input = vectorizer.transform([cleaned_input])
    
    prediction = model.predict(vectorized_input)[0]
    proba = model.predict_proba(vectorized_input).max()
    
    return {
        "label": prediction,
        "confidence": float(proba),
        "message": f" The content is classified as {prediction}"
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
    

