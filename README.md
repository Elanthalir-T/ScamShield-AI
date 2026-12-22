# 🛡️ ScamShield AI

### AI-Based Suspicious Message Detection System

ScamShield AI is a beginner-friendly machine learning project designed to identify potentially fraudulent messages and distinguish them from normal messages.

## Features
- Detects suspicious messages.
- Classifies messages as Scam or Safe.
- Uses Machine Learning.
- Simple Streamlit user interface.

## Technologies Used
- Python
- Pandas
- Scikit-learn
- TF-IDF Vectorizer
- Logistic Regression
- Streamlit

## Project Files
- app.py – Web application.
- train.py – Model training.
- predict.py – Message prediction.
- messages.csv – Sample dataset.
- scamshield_model.pkl – Trained model.

## How to Run

Install dependencies:

    pip install pandas scikit-learn streamlit

Train the model:

    python train.py

Run the application:

    python -m streamlit run app.py

## Note
This is an educational prototype trained on a small sample dataset. Predictions may not be reliable for real-world scam detection.