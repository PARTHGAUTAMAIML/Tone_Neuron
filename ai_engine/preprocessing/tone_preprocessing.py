import re
import string


def preprocess_text(text):

    if not isinstance(text, str):
        return ""

    # Remove URLs
    text = re.sub(r"https?://\S+|www\.\S+", "", text)

    # Remove email addresses
    text = re.sub(r"\S+@\S+", "", text)

    # Normalize extra whitespace
    text = re.sub(r"\s+", " ", text).strip()

    # Create lowercase version
    normalized_text = text.lower()

    # Remove unnecessary punctuation only from normalized copy
    normalized_text = normalized_text.translate(
        str.maketrans("", "", string.punctuation.replace("'", ""))
    )

    return {
        "original_text": text,
        "normalized_text": normalized_text
    }


if __name__ == "__main__":

    sample = "Could you PLEASE send me the report?"

    result = preprocess_text(sample)

    print("Original Text:", result["original_text"])
    print("Normalized Text:", result["normalized_text"])