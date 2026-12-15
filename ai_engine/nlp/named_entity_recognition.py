import nltk
from nltk import word_tokenize, pos_tag, ne_chunk

nltk.download("maxent_ne_chunker_tab")
nltk.download("words")

def extract_entities(text):
    tokens = word_tokenize(text)
    tagged_words = pos_tag(tokens)
    entities = ne_chunk(tagged_words)

    return entities


if __name__ == "__main__":

    message = "Parth will join Google in Germany next Monday."

    result = extract_entities(message)

    print("Original Message:", message)
    print("\nExtracted Entities:")

    print(result)