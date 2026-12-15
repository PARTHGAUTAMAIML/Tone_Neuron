CONTEXT_KEYWORDS = {
    "email_to_professor": [
        "professor", "assignment", "lecture",
        "university", "academic", "research"
    ],

    "email_to_manager": [
        "manager", "project", "deadline",
        "meeting", "office", "work"
    ],

    "slack_to_peer": [
        "team", "colleague", "task",
        "update", "code", "discussion"
    ],

    "rental_inquiry": [
        "apartment", "rent", "landlord",
        "property", "lease", "room"
    ]
}


def detect_context(text):

    if not isinstance(text, str):
        text = ""

    text = text.lower()

    scores = {}

    for context, keywords in CONTEXT_KEYWORDS.items():

        scores[context] = sum(
            1 for keyword in keywords
            if keyword in text
        )

    best_context = max(scores, key=scores.get)

    if scores[best_context] == 0:
        best_context = "unknown"

    return {
        "predicted_context": best_context,
        "context_scores": scores
    }


if __name__ == "__main__":

    sample = "Dear Professor, I need help with my assignment."

    result = detect_context(sample)

    print("Input:", sample)
    print("\nContext Detection:")

    for key, value in result.items():
        print(f"{key}: {value}")
        