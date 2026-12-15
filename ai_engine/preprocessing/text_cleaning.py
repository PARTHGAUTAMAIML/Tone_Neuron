import re
import string


def clean_text(text):
    """
    Clean raw text for Tone Neuron NLP processing.
    """

    if not isinstance(text, str):
        return ""

    # Convert text to lowercase
    text = text.lower()

    # Remove URLs
    text = re.sub(r"https?://\S+|www\.\S+", "", text)

    # Remove email addresses
    text = re.sub(r"\S+@\S+", "", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    # Remove unnecessary punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    return text.strip()


if __name__ == "__main__":

    message = "Hello! Could you please send me the report ASAP? Thanks."

    cleaned = clean_text(message)

    print("Original Message:", message)
    print("Cleaned Message:", cleaned)