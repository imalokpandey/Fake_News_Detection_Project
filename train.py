import pandas as pd
import re
import string
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import os

# --- Configuration ---
DATA_PATH = "dataset_full.csv"
MODEL_DIR = "model"
MODEL_PATH = os.path.join(MODEL_DIR, "fake_news_model.pkl")
VECTORIZER_PATH = os.path.join(MODEL_DIR, "tfidf_vectorizer.pkl")

# --- Helper Functions ---
def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(f"[{string.punctuation}]", "", text)
    text = re.sub(r"\d+", "", text)  # Remove numbers
    return text

def train_model():
    print("Loading dataset...")
    print("Loading dataset...")

if os.path.exists("dataset_full.csv"):
    df = pd.read_csv("dataset_full.csv")

elif os.path.exists("Fake.csv") and os.path.exists("True.csv"):
    fake = pd.read_csv("Fake.csv")
    true = pd.read_csv("True.csv")

    fake["label"] = 0   # Fake news
    true["label"] = 1   # Real news

    df = pd.concat([fake, true], axis=0)
    df = df[["text", "label"]]

else:
    raise FileNotFoundError("No dataset found. Please add dataset_full.csv or Fake.csv & True.csv")

    print(f"Dataset loaded: {len(df)} records")

   



    print(f"Dataset loaded: {len(df)} records")

    print("Preprocessing data...")
    # Handle potentially missing values
    df.fillna("", inplace=True)
    
    # Combine title and text if available for better context
    if 'title' in df.columns:
        print("Combining title and text...")
        df['combined_text'] = df['title'] + " " + df['text']
        df['text_clean'] = df['combined_text'].apply(clean_text)
    else:
        df['text_clean'] = df['text'].apply(clean_text)
    
    X = df['text_clean']
    y = df['label']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Vectorization
    print("Vectorizing text...")
    vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)
    
    # Training
    print("Training model...")
    model = LogisticRegression()
    model.fit(X_train_tfidf, y_train)
    
    # Evaluation
    y_pred = model.predict(X_test_tfidf)
    acc = accuracy_score(y_test, y_pred)
    print(f"Model Accuracy: {acc*100:.2f}%")
    print(classification_report(y_test, y_pred))
    
    # Save artifacts
    if not os.path.exists(MODEL_DIR):
        os.makedirs(MODEL_DIR)
        
    print("Saving model and vectorizer...")
    joblib.dump(model, MODEL_PATH)
    joblib.dump(vectorizer, VECTORIZER_PATH)
    print("Done!")

if __name__ == "__main__":
    train_model()
