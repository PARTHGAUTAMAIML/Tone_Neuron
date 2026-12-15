from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


messages = [
    "Could you please help me?",
    "I would appreciate your assistance.",
    "Would you kindly send the document?",
    "Please let me know when you are available.",
    "Send me the report now.",
    "Finish this immediately.",
    "Do this without delay.",
    "I need this right away.",
    "The meeting is tomorrow.",
    "I received your message.",
    "The report contains five pages.",
    "Our class starts at nine."
]

labels = [
    "Polite", "Polite", "Polite", "Polite",
    "Direct", "Direct", "Direct", "Direct",
    "Neutral", "Neutral", "Neutral", "Neutral"
]


X_train, X_test, y_train, y_test = train_test_split(
    messages,
    labels,
    test_size=0.25,
    random_state=42,
    stratify=labels
)


model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])


model.fit(X_train, y_train)

predictions = model.predict(X_test)


print("Actual Labels:", y_test)
print("Predictions:", predictions)

print("\nAccuracy:")
print(accuracy_score(y_test, predictions))

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))