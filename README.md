# Fake News Detector

A full-stack AI application that detects fake news articles using Machine Learning. The system uses a **Logistic Regression** model trained on 44,000+ news articles to classify text as "Real" or "Fake".

---

## 🏗️ Project Architecture

The application consists of three main services communicating with each other:

1.  **Frontend (UI)**: The user interface.
    *   **Tech**: HTML, Tailwind CSS (CDN), Vanilla JavaScript.
    *   **Style**: Shadcn/UI Premium Dark Theme with Glassmorphism.
2.  **Backend (Gateway)**: The API server.
    *   **Tech**: Node.js, Express.js.
    *   **Role**: Acts as a gateway between the frontend and the ML service, handling API requests.
3.  **ML Service (Brain)**: The intelligence layer.
    *   **Tech**: Python, FastAPI, Scikit-learn, Pandas.
    *   **Role**: Loads the trained model and performs predictions on incoming text.
    *   
---

## 🧠 How It Works

### 1. The Machine Learning Model (`ml-service/`)
*   **Data Source**: We used a large Kaggle dataset containing ~44,000 news articles (21,000 Fake, 23,000 Real).
*   **Training Process** (`train.py`):
    1.  **Data Loading**: Reads `dataset_full.csv`.
    2.  **Cleaning**: Removes punctuation, numbers, and converts text to lowercase.
    3.  **Feature Extraction**: Uses **TF-IDF (Term Frequency-Inverse Document Frequency)** to convert text into numerical vectors. This helps the AI understand which words are "important" in distinguishing fake vs. real news.
    4.  **Algorithm**: Uses **Logistic Regression**, a statistical method perfect for binary classification (Real vs Fake).
    5.  **Accuracy**: The model achieves **~98% accuracy**.
*   **Serving** (`main.py`): A **FastAPI** application exposes a `/predict` endpoint that takes text input and returns the prediction.

### 2. The Backend (`backend/`)
*   A lightweight **Node.js** server (`server.js`).
*   It exposes an endpoint `/api/check-news`.
*   When the frontend sends news text, this backend forwards it to the Python ML Service (`http://localhost:8000/predict`) and returns the result. This architecture separates concerns and allows for better scalability.

### 3. The Frontend (`frontend/`)
*   A modern, responsive web page built with **HTML5**.
*   **Tailwind CSS** is used for styling, implementing a "Shadcn/UI - Zinc Dark" aesthetic.
*   **Key Features**:
    *   Glassmorphism effects (blurred backgrounds).
    *   Premium animations (floating blobs).
    *   Interactive status indicators (Green for Real, Red for Fake).

---

## 🚀 How to Run

### Prerequisite
Ensure you have **Python 3.x** and **Node.js** installed.

### Step 1: Start the ML Service
```bash
cd ml-service
pip install -r requirements.txt
python3 main.py
```
*Server will start on `http://localhost:8000`*

### Step 2: Start the Backend
```bash
cd backend
npm install
node server.js
```
*Server will start on `http://localhost:3000`*

### Step 3: Open the Frontend
Simply open `frontend/index.html` in your web browser.

---

## 🧪 Testing

You can copy-paste any news article into the text box. The AI will analyze the writing style and word patterns to determine if it matches known "Fake" or "Real" news characteristics.

**Example Fake News Pattern**: "Aliens landed...", "Drinking bleach cures...", highly emotional or sensationalist language.
**Example Real News Pattern**: "Government officials announced...", "According to reports...", neutral and factual language.
