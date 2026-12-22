
import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Create sample dataset
data = {
    "message": [
        "Share your OTP to verify your bank account",
        "You won a lottery claim your prize now",
        "Pay registration fee to get a job",
        "Your account will be blocked verify KYC",
        "Click this link to win a free phone",
        "Send your UPI PIN to receive money",
        "Pay processing fee to get your reward",
        "Your SIM will be deactivated verify now",
        "Congratulations you won a cash prize",
        "Your electricity will be disconnected pay now",
        "Send bank details to receive your refund",
        "Claim your free gift by clicking here",
        "Your credit card is blocked verify details",
        "Pay money to unlock your lottery prize",
        "Urgent verify your password immediately",
        "You have won a free holiday package",
        "Your parcel is held pay a fee now",
        "Get a guaranteed job by paying a fee",
        "Update your bank details using this link",
        "Claim your reward before it expires",
        "Your class starts at 10 AM tomorrow",
        "Your assignment deadline is Friday",
        "Your order has been delivered",
        "Please attend the college meeting",
        "Your train ticket is confirmed",
        "The examination timetable is published",
        "Your payment receipt is available",
        "The library will close at 5 PM",
        "Your interview is scheduled tomorrow",
        "The workshop registration is confirmed",
        "Please bring your ID card",
        "Your course certificate is ready",
        "The meeting has been postponed",
        "Your monthly statement is available",
        "The college will remain closed Sunday",
        "Your package has been shipped",
        "Please call me when you arrive",
        "The exam results are published",
        "Your appointment is confirmed",
        "The class timetable is updated"
    ],

    "label": [
        "Scam", "Scam", "Scam", "Scam", "Scam",
        "Scam", "Scam", "Scam", "Scam", "Scam",
        "Scam", "Scam", "Scam", "Scam", "Scam",
        "Scam", "Scam", "Scam", "Scam", "Scam",
        "Safe", "Safe", "Safe", "Safe", "Safe",
        "Safe", "Safe", "Safe", "Safe", "Safe",
        "Safe", "Safe", "Safe", "Safe", "Safe",
        "Safe", "Safe", "Safe", "Safe", "Safe"
    ]
}

df = pd.DataFrame(data)

# Save dataset
df.to_csv("messages.csv", index=False)

# Split data
X = df["message"]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Build machine learning pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train model
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("ScamShield AI Model Training Completed!")
print("Test Accuracy:", round(accuracy * 100, 2), "%")

# Save model
with open("scamshield_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model saved successfully!")
print("Dataset saved successfully!")
