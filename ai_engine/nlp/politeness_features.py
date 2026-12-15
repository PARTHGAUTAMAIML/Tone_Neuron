import re


POLITE_PHRASES = [
    "please",
    "thank you",
    "thanks",
    "could you",
    "would you",
    "would you mind",
    "could you please",
    "i would appreciate",
    "if possible",
    "when convenient"
]


DIRECT_PHRASES = [
    "do this",
    "send me",
    "give me",
    "i need this",
    "you must",
    "do it now"
]


def extract_politeness_features(text):

    if not isinstance(text, str):
        text = ""

    text_lower = text.lower()

    features = {}

    # Count polite expressions
    features["polite_phrase_count"] = sum(
        text_lower.count(phrase)
        for phrase in POLITE_PHRASES
    )

    # Count direct expressions
    features["direct_phrase_count"] = sum(
        text_lower.count(phrase)
        for phrase in DIRECT_PHRASES
    )

    # Detect question format
    features["has_question"] = int("?" in text)

    # Detect gratitude
    features["has_gratitude"] = int(
        "thank you" in text_lower or "thanks" in text_lower
    )

    # Detect modal verbs
    features["has_modal"] = int(
        bool(re.search(r"\b(could|would|might|may)\b", text_lower))
    )

    # Count words
    features["word_count"] = len(text.split())

    return features


if __name__ == "__main__":

    sample = "Could you please send me the report?"

    result = extract_politeness_features(sample)

    print("Text:", sample)
    print("\nExtracted Features:")

    for feature, value in result.items():
        print(f"{feature}: {value}")