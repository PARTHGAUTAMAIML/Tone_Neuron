import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


messages = [
    "Could you please help me?",
    "I would appreciate your assistance.",
    "Would you kindly send the document?",
    "Send me the report now.",
    "Finish this immediately.",
    "Do this without delay.",
    "The meeting is tomorrow.",
    "I received your message."
]

labels = [
    "Polite", "Polite", "Polite",
    "Direct", "Direct", "Direct",
    "Neutral", "Neutral"
]


# Create and train model
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

model.fit(messages, labels)


# Save trained model
joblib.dump(
    model,
    "ai_engine/ml_models/tone_model.pkl"
)

print("Model successfully saved!")


# Load saved model
loaded_model = joblib.load(
    "ai_engine/ml_models/tone_model.pkl"
)


# Test loaded model
test_message = "Could you please send me the report?"

prediction = loaded_model.predict([test_message])

print("Message:", test_message)
print("Predicted Tone:", prediction[0])