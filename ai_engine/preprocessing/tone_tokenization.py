import re


def tokenize_text(text):

    if not isinstance(text, str):
        return {
            "words": [],
            "sentences": []
        }

    # Extract words while preserving contractions
    words = re.findall(r"\b[\w']+\b", text.lower())

    # Split text into sentences
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())

    sentences = [
        sentence for sentence in sentences if sentence
    ]

    return {
        "words": words,
        "sentences": sentences
    }


if __name__ == "__main__":

    sample = "Could you please send me the report? I need it tomorrow."

    result = tokenize_text(sample)

    print("Words:", result["words"])
    print("Sentences:", result["sentences"])