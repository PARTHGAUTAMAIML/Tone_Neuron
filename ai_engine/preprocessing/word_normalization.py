import nltk

from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.corpus import wordnet

# Download required linguistic resources
nltk.download("wordnet")
nltk.download("omw-1.4")

# Initialize tools
stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()


def perform_stemming(words):
    return [stemmer.stem(word) for word in words]


def perform_lemmatization(words):
    return [lemmatizer.lemmatize(word) for word in words]


if __name__ == "__main__":

    words = ["playing", "studies", "connected", "mice", "cars"]

    print("Original Words:", words)

    stemmed = perform_stemming(words)
    print("After Stemming:", stemmed)

    lemmatized = perform_lemmatization(words)
    print("After Lemmatization:", lemmatized)