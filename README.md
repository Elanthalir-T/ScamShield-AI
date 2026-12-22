# 🛡️ ScamShield AI
### AI-Based Suspicious Message Detection System

## 📌 About the Project
ScamShield AI is a Machine Learning-based project that identifies potentially suspicious text messages and classifies them into two categories: **Scam** and **Safe**.

It uses Natural Language Processing (NLP) techniques to analyze text and predict whether a message may be suspicious.

## 🎯 Objectives
- Detect potentially suspicious messages.
- Classify messages as Scam or Safe.
- Demonstrate the practical use of Machine Learning and NLP.
- Provide a simple and user-friendly interface.

## 🛠️ Technologies Used
- Python
- Pandas
- Scikit-learn
- NLP
- TF-IDF Vectorization
- Logistic Regression
- Streamlit

## ⚙️ Features
- Text message analysis
- Scam and Safe classification
- Machine Learning prediction
- Interactive Streamlit interface
- Simple and beginner-friendly design

## 📂 Project Structure
```text
ScamShield_AI/
│
├── train_model.py
├── predict.py
├── app.py
├── messages.csv
└── scamshield_model.pkl
```

## 🚀 How to Run the Project

### 1. Install Required Libraries
```bash
pip install pandas scikit-learn streamlit
```

### 2. Train the Model
```bash
python train_model.py
```

### 3. Run the Web Application
```bash
python -m streamlit run app.py
```

### 4. Run the Prediction Program
```bash
python predict.py
```

## 🔍 How It Works
1. The user enters a text message.
2. TF-IDF converts the text into numerical features.
3. Logistic Regression analyzes the features.
4. The model predicts the message category.
5. The result is displayed as Scam or Safe.

## ⚠️ Disclaimer
This project is developed for educational purposes. It uses a small sample dataset and its predictions are not guaranteed to be accurate. It should not be used as the sole method for identifying scams.


## Testing Results

| Test Message | Prediction |
|---|---|
| Free iPhone offer | SCAM |
| College message | SAFE |
| Bank account warning | SCAM |

All 3 test cases passed successfully.

## 👩‍💻 Developer
**Elanthalir**

AI & ML Student
