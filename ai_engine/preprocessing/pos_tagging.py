import nltk
from nltk import word_tokenize, pos_tag

nltk.download("averaged_perceptron_tagger_eng")

def tag_parts_of_speech(text):
    tokens = word_tokenize(text)
    return pos_tag(tokens)


if __name__ == "__main__":

    message = "Could you please send the important report tomorrow?"

    tagged_words = tag_parts_of_speech(message)

    print("Original Message:", message)
    print("\nPOS Tags:")

    for word, tag in tagged_words:
        print(f"{word:15} {tag}")