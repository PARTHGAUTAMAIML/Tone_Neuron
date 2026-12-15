import re


def extract_keywords(text):

    if not isinstance(text, str):
        return set()

    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    stopwords = {
        "the", "is", "am", "are", "a", "an",
        "to", "of", "in", "on", "for", "with",
        "could", "would", "you", "please", "me",
        "i", "we", "my", "your", "this", "that"
    }

    return {
        word for word in words
        if word not in stopwords
    }


def check_meaning_preservation(original, rewritten):

    original_keywords = extract_keywords(original)
    rewritten_keywords = extract_keywords(rewritten)

    if not original_keywords:
        return {
            "overlap_score": None,
            "missing_keywords": [],
            "status": "Unable to evaluate"
        }

    overlap = original_keywords.intersection(
        rewritten_keywords
    )

    score = len(overlap) / len(original_keywords)

    missing = original_keywords - rewritten_keywords

    return {
        "overlap_score": round(score, 2),
        "missing_keywords": sorted(missing),
        "status": (
            "Review recommended"
            if missing
            else "All original keywords retained"
        )
    }


if __name__ == "__main__":

    original = "Please send me the project report tomorrow."

    rewritten = "Could you kindly share the project report by tomorrow?"

    result = check_meaning_preservation(
        original,
        rewritten
    )

    print("\n===== MEANING PRESERVATION =====")

    for key, value in result.items():
        print(f"{key}: {value}")