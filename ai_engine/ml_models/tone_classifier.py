from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


# Training dataset
messages = [
    "Could you please help me?",
    "I would appreciate your assistance.",
    "Would you kindly send the document?",
    "Send me the report now.",
    "Finish this immediately.",
    "Do this without delay.",
    "The meeting is tomorrow.",
    "I received your message.",
    "The report contains five pages."
]

labels = [
    "Polite",
    "Polite",
    "Polite",
    "Direct",
    "Direct",
    "Direct",
    "Neutral",
    "Neutral",
    "Neutral"
]


# Create ML pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])


# Train model
model.fit(messages, labels)


def predict_tone(text):
    prediction = model.predict([text])[0]
    return prediction


if __name__ == "__main__":

    test_message = "Could you send me the report?"

    result = predict_tone(test_message)

    print("Message:", test_message)
    print("Predicted Tone:", result)