import joblib
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

# Demonstration training data
data = {
    "text": [
        "Could you please help me?",
        "Thank you for your assistance.",
        "Would you mind reviewing this?",
        "I appreciate your help.",
        "Send me the report now.",
        "Do this immediately.",
        "Give me the file.",
        "Complete this task now.",
        "The meeting is tomorrow.",
        "The report is ready.",
        "I received your message.",
        "The document is attached."
    ],

    "tone": [
        "Polite", "Polite", "Polite", "Polite",
        "Direct", "Direct", "Direct", "Direct",
        "Neutral", "Neutral", "Neutral", "Neutral"
    ]
}

df = pd.DataFrame(data)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    df["text"],
    df["tone"],
    test_size=0.25,
    random_state=42,
    stratify=df["tone"]
)

# Create ML pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train model
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

print("===== TONE CLASSIFICATION =====")

print("Accuracy:", accuracy_score(y_test, predictions))

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    zero_division=0
))

# Test custom message
message = ["Could you please send me the document?"]

prediction = model.predict(message)

print("\nCustom Message:", message[0])
print("Predicted Tone:", prediction[0])
joblib.dump(
    model,
    "ai_engine/ml_models/tone_model.pkl"
)

print("\nModel saved successfully!")