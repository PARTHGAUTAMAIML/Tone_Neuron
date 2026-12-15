import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords

# Download required NLTK resources
nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")


def word_tokenization(text):
    return word_tokenize(text)


def sentence_tokenization(text):
    return sent_tokenize(text)


def remove_stopwords(tokens):
    stop_words = set(stopwords.words("english"))

    return [
        word for word in tokens
        if word.lower() not in stop_words
    ]


if __name__ == "__main__":

    message = "Could you please send me the report? I need it tomorrow."

    print("Original Message:", message)

    words = word_tokenization(message)
    print("\nWord Tokens:", words)

    sentences = sentence_tokenization(message)
    print("\nSentence Tokens:", sentences)

    filtered_words = remove_stopwords(words)
    print("\nAfter Stopword Removal:", filtered_words)